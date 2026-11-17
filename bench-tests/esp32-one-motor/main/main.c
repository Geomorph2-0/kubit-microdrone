#include <stdbool.h>
#include <stdint.h>
#include "driver/gpio.h"
#include "driver/uart.h"
#include "esp_log.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

#define MOTOR_GPIO GPIO_NUM_25
#define SHORT_PULSE_MS 200
#define LONG_PULSE_MS 2000

static const char *TAG = "one_motor";

void app_main(void)
{
    // Keep the gate low before configuring the pin as an output.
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

    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_0, 256, 0, 0, NULL, 0));
    ESP_ERROR_CHECK(uart_flush_input(UART_NUM_0));
    ESP_LOGI(TAG, "GPIO25 LOW. Remove propeller; set motor supply voltage/current limit.");
    ESP_LOGI(TAG, "Send t for %d ms or l for %d ms; s stops a running pulse.",
             SHORT_PULSE_MS, LONG_PULSE_MS);

    uint8_t key;
    uint32_t duration_ms = 0;
    while (true) {
        int n = uart_read_bytes(UART_NUM_0, &key, 1, pdMS_TO_TICKS(100));
        if (n == 1) {
            if (key == 't') {
                duration_ms = SHORT_PULSE_MS;
                break;
            }
            if (key == 'l') {
                duration_ms = LONG_PULSE_MS;
                break;
            }
        }
    }

    ESP_LOGW(TAG, "Motor on for at most %lu ms; send s to stop early",
             (unsigned long)duration_ms);
    ESP_ERROR_CHECK(gpio_set_level(MOTOR_GPIO, 1));
    const TickType_t started = xTaskGetTickCount();
    bool stopped_early = false;
    while (xTaskGetTickCount() - started < pdMS_TO_TICKS(duration_ms)) {
        if (uart_read_bytes(UART_NUM_0, &key, 1, 0) == 1 && key == 's') {
            stopped_early = true;
            break;
        }
        vTaskDelay(pdMS_TO_TICKS(10));
    }
    ESP_ERROR_CHECK(gpio_set_level(MOTOR_GPIO, 0));
    ESP_LOGW(TAG, "Motor off%s. GPIO25 LOW. Test disarmed until firmware reset.",
             stopped_early ? " (serial stop)" : " (time limit)");
    while (true) {
        vTaskDelay(pdMS_TO_TICKS(1000));
    }
}
