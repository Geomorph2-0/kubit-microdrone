#include <math.h>
#include <stdint.h>
#include "driver/i2c_master.h"
#include "esp_log.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "hw123_candidate.h"

static const char *TAG = "mpu_check";

static esp_err_t read_register(i2c_master_dev_handle_t device, uint8_t reg,
                               uint8_t *data, size_t length)
{
    return i2c_master_transmit_receive(device, &reg, 1, data, length, 100);
}

static esp_err_t write_register(i2c_master_dev_handle_t device, uint8_t reg, uint8_t value)
{
    const uint8_t data[] = {reg, value};
    return i2c_master_transmit(device, data, sizeof(data), 100);
}

static float magnitude(const float v[3])
{
    return sqrtf(v[0]*v[0] + v[1]*v[1] + v[2]*v[2]);
}

void app_main(void)
{
    ESP_LOGI(TAG, "Kubit ESP32 sensor-only check; no motor outputs or Wi-Fi");
    ESP_LOGI(TAG, "SDA=GPIO21 SCL=GPIO22, 100 kHz; INT is not used");
    ESP_LOGI(TAG, "5 November HW-123 candidate: bench-only acceleration correction; +/-2 g, gyro raw +/-250 dps");
    ESP_LOGI(TAG, "Candidate is specific to this HW-123; not validated for GY-521 or flight.");
    const i2c_master_bus_config_t bus_config = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = GPIO_NUM_21,
        .scl_io_num = GPIO_NUM_22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    i2c_master_bus_handle_t bus;
    ESP_ERROR_CHECK(i2c_new_master_bus(&bus_config, &bus));

    uint16_t address = 0;
    for (uint16_t candidate = 0x68; candidate <= 0x69; ++candidate) {
        esp_err_t result = i2c_master_probe(bus, candidate, 100);
        if (result == ESP_OK) {
            address = candidate;
            break;
        }
        ESP_LOGI(TAG, "Address 0x%02x: %s", candidate, esp_err_to_name(result));
    }
    if (!address) {
        ESP_LOGW(TAG, "No device at 0x68/0x69. With no sensor attached this is expected.");
        ESP_LOGW(TAG, "Unplug USB before checking VCC, GND, SDA, SCL and AD0; reconnect to retry.");
        ESP_ERROR_CHECK(i2c_del_master_bus(bus));
        return;
    }

    const i2c_device_config_t device_config = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = address,
        .scl_speed_hz = 100000,
    };
    i2c_master_dev_handle_t device;
    ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &device_config, &device));
    uint8_t identity = 0;
    ESP_ERROR_CHECK(read_register(device, 0x75, &identity, 1));
    ESP_LOGI(TAG, "Found device at 0x%02x; WHO_AM_I=0x%02x (MPU6050 expects 0x68)", address, identity);
    if (identity != 0x68) {
        ESP_LOGE(TAG, "Unexpected identity. Check the module marking; no configuration written.");
        ESP_ERROR_CHECK(i2c_master_bus_rm_device(device));
        ESP_ERROR_CHECK(i2c_del_master_bus(bus));
        return;
    }

    ESP_ERROR_CHECK(write_register(device, 0x6B, 0x80)); // Device reset.
    vTaskDelay(pdMS_TO_TICKS(100));
    ESP_ERROR_CHECK(write_register(device, 0x6B, 0x01)); // Awake, gyro X PLL clock.
    ESP_ERROR_CHECK(write_register(device, 0x6C, 0x00)); // Enable all sensor axes.
    ESP_ERROR_CHECK(write_register(device, 0x1A, 0x03)); // Low-pass filter.
    ESP_ERROR_CHECK(write_register(device, 0x19, 0x09)); // 100 Hz internal sample rate.
    ESP_ERROR_CHECK(write_register(device, 0x1B, 0x00)); // Gyro +/-250 degrees/second.
    ESP_ERROR_CHECK(write_register(device, 0x1C, 0x00)); // Accelerometer +/-2 g.
    vTaskDelay(pdMS_TO_TICKS(100));
    uint8_t ranges[2];
    ESP_ERROR_CHECK(read_register(device, 0x1B, ranges, sizeof(ranges)));
    if (ranges[0] != 0 || ranges[1] != 0) {
        ESP_LOGE(TAG, "Range configuration did not read back correctly; stopping.");
        ESP_ERROR_CHECK(i2c_master_bus_rm_device(device));
        ESP_ERROR_CHECK(i2c_del_master_bus(bus));
        return;
    }
    ESP_LOGI(TAG, "Readings at 5 Hz: acceleration in g; angular rate in degrees/second.");
    ESP_LOGI(TAG, "Raw and candidate-corrected acceleration side by side; gyro is uncorrected.");
    unsigned failures = 0;
    unsigned attempts = 0, valid = 0, invalid = 0, transport_failed = 0;
    while (true) {
        uint8_t raw[14];
        ++attempts;
        esp_err_t result = read_register(device, 0x3B, raw, sizeof(raw));
        if (result != ESP_OK) {
            ++transport_failed;
            ESP_LOGE(TAG, "Read failed: %s; check wiring/power with USB unplugged", esp_err_to_name(result));
            if (++failures >= 5) {
                ESP_LOGE(TAG, "Five consecutive failures; press EN after fixing the connection.");
                break;
            }
        } else {
            failures = 0;
            hw123_sample_t sample;
            if (!hw123_decode_candidate(raw, &sample)) {
                ++invalid;
                ESP_LOGE(TAG, "INVALID all-six-channel-zero payload; I2C succeeded; excluded from valid readings (invalid=%u)", invalid);
            } else {
                ++valid;
                ESP_LOGI(TAG, "raw_accel[g]=%+.5f,%+.5f,%+.5f raw_norm=%.5f corrected_accel[g]=%+.5f,%+.5f,%+.5f corrected_norm=%.5f gyro_raw[dps]=%+.3f,%+.3f,%+.3f",
                         sample.raw_g[0], sample.raw_g[1], sample.raw_g[2], magnitude(sample.raw_g),
                         sample.corrected_g[0], sample.corrected_g[1], sample.corrected_g[2], magnitude(sample.corrected_g),
                         sample.gyro_raw_dps[0], sample.gyro_raw_dps[1], sample.gyro_raw_dps[2]);
            }
        }
        if (attempts % 25 == 0) {
            ESP_LOGI(TAG, "Read totals: valid=%u invalid=%u transport_failed=%u", valid, invalid, transport_failed);
        }
        vTaskDelay(pdMS_TO_TICKS(200));
    }
    ESP_LOGI(TAG, "Final read totals: valid=%u invalid=%u transport_failed=%u", valid, invalid, transport_failed);
    ESP_ERROR_CHECK(i2c_master_bus_rm_device(device));
    ESP_ERROR_CHECK(i2c_del_master_bus(bus));
}
