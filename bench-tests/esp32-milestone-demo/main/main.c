#include <math.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#include "driver/gpio.h"
#include "driver/i2c_master.h"
#include "driver/ledc.h"
#include "driver/uart.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "hw123_candidate.h"

#define MOTOR_GPIO GPIO_NUM_25
#define PWM_MODE LEDC_LOW_SPEED_MODE
#define PWM_TIMER LEDC_TIMER_0
#define PWM_CHANNEL LEDC_CHANNEL_0
#define PWM_BITS LEDC_TIMER_10_BIT
#define PWM_MAX 1023U
#define SENSOR_INTERVAL_US 200000LL
#define MAX_RUN_MS 5000U
#define GYRO_CAL_SAMPLES 100U

static const char *TAG = "milestone1";
static i2c_master_dev_handle_t sensor;
static float gyro_bias[3];
static unsigned motor_percent;
static int64_t motor_deadline_us;

static esp_err_t read_reg(uint8_t reg, uint8_t *data, size_t length)
{
    return i2c_master_transmit_receive(sensor, &reg, 1, data, length, 100);
}

static esp_err_t write_reg(uint8_t reg, uint8_t value)
{
    const uint8_t data[] = {reg, value};
    return i2c_master_transmit(sensor, data, sizeof(data), 100);
}

static bool read_sample(hw123_sample_t *sample)
{
    uint8_t raw[14];
    if (read_reg(0x3B, raw, sizeof(raw)) != ESP_OK) return false;
    return hw123_decode_candidate(raw, sample);
}

static void motor_off(const char *reason)
{
    ESP_ERROR_CHECK(ledc_set_duty(PWM_MODE, PWM_CHANNEL, 0));
    ESP_ERROR_CHECK(ledc_update_duty(PWM_MODE, PWM_CHANNEL));
    motor_percent = 0;
    motor_deadline_us = 0;
    ESP_LOGW(TAG, "MOTOR OFF: %s", reason);
}

static void motor_on(unsigned percent, unsigned duration_ms)
{
    const uint32_t duty = (PWM_MAX * percent + 50U) / 100U;
    ESP_ERROR_CHECK(ledc_set_duty(PWM_MODE, PWM_CHANNEL, duty));
    ESP_ERROR_CHECK(ledc_update_duty(PWM_MODE, PWM_CHANNEL));
    motor_percent = percent;
    motor_deadline_us = esp_timer_get_time() + (int64_t)duration_ms * 1000;
    ESP_LOGW(TAG, "MOTOR ON: %u%% PWM for at most %u ms", percent, duration_ms);
}

static bool init_sensor(void)
{
    const i2c_master_bus_config_t bus_cfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = GPIO_NUM_21,
        .scl_io_num = GPIO_NUM_22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    i2c_master_bus_handle_t bus;
    ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
    uint16_t address = 0;
    for (uint16_t candidate = 0x68; candidate <= 0x69; ++candidate) {
        if (i2c_master_probe(bus, candidate, 100) == ESP_OK) {
            address = candidate;
            break;
        }
    }
    if (!address) {
        ESP_LOGE(TAG, "No MPU-6050 at 0x68 or 0x69. Motor remains disabled.");
        return false;
    }
    const i2c_device_config_t device_cfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = address,
        .scl_speed_hz = 100000,
    };
    ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &device_cfg, &sensor));
    uint8_t identity = 0;
    if (read_reg(0x75, &identity, 1) != ESP_OK || identity != 0x68) {
        ESP_LOGE(TAG, "Unexpected WHO_AM_I; motor remains disabled.");
        return false;
    }
    if (write_reg(0x6B, 0x80) != ESP_OK) return false;
    vTaskDelay(pdMS_TO_TICKS(100));
    if (write_reg(0x6B, 0x01) != ESP_OK ||
        write_reg(0x6C, 0x00) != ESP_OK ||
        write_reg(0x1A, 0x03) != ESP_OK ||
        write_reg(0x19, 0x09) != ESP_OK ||
        write_reg(0x1B, 0x00) != ESP_OK ||
        write_reg(0x1C, 0x00) != ESP_OK) {
        ESP_LOGE(TAG, "Sensor setup failed; motor remains disabled.");
        return false;
    }
    vTaskDelay(pdMS_TO_TICKS(100));
    uint8_t ranges[2];
    if (read_reg(0x1B, ranges, sizeof(ranges)) != ESP_OK || ranges[0] || ranges[1]) {
        ESP_LOGE(TAG, "Sensor range readback failed; motor remains disabled.");
        return false;
    }
    ESP_LOGI(TAG, "HW-123 WHO_AM_I=0x%02x, SDA21 SCL22, +/-2 g, +/-250 dps", identity);
    return true;
}

static bool calibrate_gyro(void)
{
    // Startup zero-rate estimate for this session. Keep the board motionless.
    double sum[3] = {0}, sumsq[3] = {0};
    ESP_LOGI(TAG, "Keep HW-123 still: measuring gyro zero (%u samples)", GYRO_CAL_SAMPLES);
    for (unsigned n = 0; n < GYRO_CAL_SAMPLES; ++n) {
        hw123_sample_t sample;
        if (!read_sample(&sample)) {
            ESP_LOGE(TAG, "Bad sample during gyro zero; motor remains disabled.");
            return false;
        }
        for (unsigned axis = 0; axis < 3; ++axis) {
            const double value = sample.gyro_raw_dps[axis];
            sum[axis] += value;
            sumsq[axis] += value * value;
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
    for (unsigned axis = 0; axis < 3; ++axis) {
        const double mean = sum[axis] / GYRO_CAL_SAMPLES;
        const double variance = sumsq[axis] / GYRO_CAL_SAMPLES - mean * mean;
        if (variance > 2.25) {
            ESP_LOGE(TAG, "Motion during gyro zero (axis %u); reset while still.", axis);
            return false;
        }
        gyro_bias[axis] = (float)mean;
    }
    ESP_LOGI(TAG, "GYRO ZERO dps: x=%+.3f y=%+.3f z=%+.3f",
             gyro_bias[0], gyro_bias[1], gyro_bias[2]);
    return true;
}

static void handle_command(const char *line)
{
    if (strcmp(line, "stop") == 0 || strcmp(line, "s") == 0) {
        motor_off("serial stop");
        return;
    }
    if (strcmp(line, "help") == 0) {
        ESP_LOGI(TAG, "Commands: m <percent 30..100> <milliseconds 100..5000> | stop | help");
        return;
    }
    unsigned percent, duration_ms;
    char extra;
    if (sscanf(line, "m %u %u %c", &percent, &duration_ms, &extra) == 2 &&
        percent >= 30 && percent <= 100 &&
        duration_ms >= 100 && duration_ms <= MAX_RUN_MS) {
        if (motor_percent) {
            ESP_LOGW(TAG, "Motor already running. Send stop before another command.");
        } else {
            motor_on(percent, duration_ms);
        }
    } else {
        ESP_LOGW(TAG, "Invalid command. Use: m <30..100> <100..5000> or stop");
    }
}

void app_main(void)
{
    ESP_ERROR_CHECK(gpio_set_level(MOTOR_GPIO, 0));
    const gpio_config_t output = {
        .pin_bit_mask = 1ULL << MOTOR_GPIO,
        .mode = GPIO_MODE_OUTPUT,
        .pull_up_en = GPIO_PULLUP_DISABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE,
    };
    ESP_ERROR_CHECK(gpio_config(&output));
    ESP_ERROR_CHECK(gpio_set_level(MOTOR_GPIO, 0));

    if (!init_sensor() || !calibrate_gyro()) {
        ESP_LOGE(TAG, "Demo not armed. Fix sensor/keep still, then reset.");
        return;
    }

    const ledc_timer_config_t timer_cfg = {
        .speed_mode = PWM_MODE,
        .duty_resolution = PWM_BITS,
        .timer_num = PWM_TIMER,
        .freq_hz = 20000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&timer_cfg));
    const ledc_channel_config_t channel_cfg = {
        .gpio_num = MOTOR_GPIO,
        .speed_mode = PWM_MODE,
        .channel = PWM_CHANNEL,
        .intr_type = LEDC_INTR_DISABLE,
        .timer_sel = PWM_TIMER,
        .duty = 0,
        .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&channel_cfg));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_0, 256, 0, 0, NULL, 0));
    ESP_ERROR_CHECK(uart_flush_input(UART_NUM_0));
    ESP_LOGI(TAG, "READY. Candidate corrected accel + stationary gyro zero; not flight validated.");
    ESP_LOGI(TAG, "Single keys: v=toggle displayed readings, 1=70%%/2s, 2=100%%/0.5s, x=stop.");
    ESP_LOGI(TAG, "Custom command: m 70 2000 then Enter. GPIO25 is off until commanded.");

    char line[64] = {0};
    size_t used = 0;
    bool show_sensor = true;
    int64_t next_sensor_us = esp_timer_get_time();
    while (true) {
        const int64_t now = esp_timer_get_time();
        if (motor_percent && now >= motor_deadline_us) motor_off("time limit");
        if (now >= next_sensor_us) {
            hw123_sample_t sample;
            if (!read_sample(&sample)) {
                if (motor_percent) motor_off("sensor read/validity failure");
                ESP_LOGE(TAG, "INVALID sensor sample; reset after fixing sensor.");
                break;
            }
            if (show_sensor) {
                const float *a = sample.corrected_g;
                const float norm = sqrtf(a[0]*a[0] + a[1]*a[1] + a[2]*a[2]);
                ESP_LOGI(TAG, "SENSOR accel_candidate_g=%+.3f,%+.3f,%+.3f norm=%.3f gyro_zeroed_dps=%+.2f,%+.2f,%+.2f motor=%u%%",
                         a[0], a[1], a[2], norm,
                         sample.gyro_raw_dps[0] - gyro_bias[0],
                         sample.gyro_raw_dps[1] - gyro_bias[1],
                         sample.gyro_raw_dps[2] - gyro_bias[2], motor_percent);
            }
            next_sensor_us = esp_timer_get_time() + SENSOR_INTERVAL_US;
        }
        uint8_t key;
        if (uart_read_bytes(UART_NUM_0, &key, 1, pdMS_TO_TICKS(10)) == 1) {
            if (key == 'x') {
                used = 0;
                motor_off("single-key stop");
            } else if (used == 0 && key == 'v') {
                show_sensor = !show_sensor;
                ESP_LOGI(TAG, "Displayed sensor readings %s; sensor checks continue",
                         show_sensor ? "ON" : "PAUSED");
            } else if (used == 0 && (key == '1' || key == '2')) {
                if (motor_percent) {
                    ESP_LOGW(TAG, "Motor already running; press x to stop");
                } else if (key == '1') {
                    motor_on(70, 2000);
                } else {
                    motor_on(100, 500);
                }
            } else if (key == '\r' || key == '\n') {
                if (used) {
                    line[used] = '\0';
                    handle_command(line);
                    used = 0;
                }
            } else if (key == 8 || key == 127) {
                if (used) --used;
            } else if (key >= 32 && key <= 126) {
                if (used + 1 < sizeof(line)) line[used++] = (char)key;
            }
        }
    }
    if (motor_percent) motor_off("demo stopped");
}
