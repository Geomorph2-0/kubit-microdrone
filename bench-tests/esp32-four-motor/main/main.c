// Kubit four-motor GPIO bench test (propellers OFF). Not ESP-Drone.
// Pins follow the 14 Nov USB-forward layout:
//   M1 front-right GPIO13 (CCW), M2 rear-right GPIO32 (CW),
//   M3 rear-left  GPIO19 (CCW), M4 front-left  GPIO4  (CW).
// Plain on/off pulses on the gate (the path proven on GPIO25 on 13 Nov), no PWM.
#include <stdbool.h>
#include <stdint.h>
#include "driver/gpio.h"
#include "driver/uart.h"
#include "esp_log.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

#define N_MOTORS 4
#define SHORT_PULSE_MS 200
#define LONG_PULSE_MS 2000
#define REST_MS 1500
#define TOTAL_ON_MS_PER_BOOT 30000

static const gpio_num_t motor_gpio[N_MOTORS] = {GPIO_NUM_13, GPIO_NUM_32,
                                                GPIO_NUM_19, GPIO_NUM_4};
static const char *TAG = "four_motor";

static void all_low(void)
{
    for (int i = 0; i < N_MOTORS; i++) {
        gpio_set_level(motor_gpio[i], 0);
    }
}

void app_main(void)
{
    // Hold every gate low before and after switching the pins to outputs.
    for (int i = 0; i < N_MOTORS; i++) {
        ESP_ERROR_CHECK(gpio_set_level(motor_gpio[i], 0));
        const gpio_config_t output = {
            .pin_bit_mask = 1ULL << motor_gpio[i],
            .mode = GPIO_MODE_OUTPUT,
            .pull_up_en = GPIO_PULLUP_DISABLE,
            .pull_down_en = GPIO_PULLDOWN_DISABLE,
            .intr_type = GPIO_INTR_DISABLE,
        };
        ESP_ERROR_CHECK(gpio_config(&output));
        ESP_ERROR_CHECK(gpio_set_level(motor_gpio[i], 0));
    }

    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_0, 256, 0, 0, NULL, 0));
    ESP_ERROR_CHECK(uart_flush_input(UART_NUM_0));
    ESP_LOGI(TAG, "All gates LOW (GPIO13/32/19/4). Props OFF; use a fuse or current limit.");
    ESP_LOGI(TAG, "Keys: 1-4 = %d ms pulse on M1-M4; a-d = %d ms pulse on M1-M4; s = stop.",
             SHORT_PULSE_MS, LONG_PULSE_MS);
    ESP_LOGI(TAG, "One motor at a time, %d ms rest, %d ms total on-time per boot.",
             REST_MS, TOTAL_ON_MS_PER_BOOT);

    uint32_t total_on_ms = 0;
    uint8_t key;
    while (true) {
        if (uart_read_bytes(UART_NUM_0, &key, 1, pdMS_TO_TICKS(100)) != 1) {
            continue;
        }
        int motor = -1;
        uint32_t duration_ms = 0;
        if (key >= '1' && key <= '4') {
            motor = key - '1';
            duration_ms = SHORT_PULSE_MS;
        } else if (key >= 'a' && key <= 'd') {
            motor = key - 'a';
            duration_ms = LONG_PULSE_MS;
        } else {
            continue; // includes 's' while idle: nothing is running
        }
        if (total_on_ms + duration_ms > TOTAL_ON_MS_PER_BOOT) {
            ESP_LOGW(TAG, "Total on-time cap reached. Reset to continue.");
            continue;
        }

        ESP_LOGW(TAG, "M%d (GPIO%d) ON for at most %lu ms; s stops early", motor + 1,
                 (int)motor_gpio[motor], (unsigned long)duration_ms);
        ESP_ERROR_CHECK(gpio_set_level(motor_gpio[motor], 1));
        const TickType_t started = xTaskGetTickCount();
        bool stopped_early = false;
        while (xTaskGetTickCount() - started < pdMS_TO_TICKS(duration_ms)) {
            if (uart_read_bytes(UART_NUM_0, &key, 1, 0) == 1 && key == 's') {
                stopped_early = true;
                break;
            }
            vTaskDelay(pdMS_TO_TICKS(10));
        }
        all_low();
        const uint32_t ran_ms =
            (xTaskGetTickCount() - started) * portTICK_PERIOD_MS;
        total_on_ms += ran_ms;
        ESP_LOGW(TAG, "M%d OFF%s after ~%lu ms. Total on-time %lu ms.", motor + 1,
                 stopped_early ? " (serial stop)" : " (time limit)",
                 (unsigned long)ran_ms, (unsigned long)total_on_ms);
        vTaskDelay(pdMS_TO_TICKS(REST_MS));
        uart_flush_input(UART_NUM_0);
    }
}
