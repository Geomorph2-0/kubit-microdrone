#include <stdint.h>
#include "driver/i2c_master.h"
#include "esp_log.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

static const char *TAG = "i2c_identify";

void app_main(void)
{
    ESP_LOGI(TAG, "Kubit I2C identification only: SDA21 SCL22; INT unused; no motors/radio/calibration.");
    ESP_LOGI(TAG, "Address probes only, plus WHO_AM_I register read at 0x68/0x69. No sensor configuration writes.");
    const i2c_master_bus_config_t config = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = GPIO_NUM_21,
        .scl_io_num = GPIO_NUM_22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    i2c_master_bus_handle_t bus;
    ESP_ERROR_CHECK(i2c_new_master_bus(&config, &bus));
    vTaskDelay(pdMS_TO_TICKS(1000));
    for (unsigned pass = 1; pass <= 3; ++pass) {
        unsigned found = 0, no_ack = 0, errors = 0;
        ESP_LOGI(TAG, "Scan %u of 3: unreserved 7-bit addresses 0x08..0x77", pass);
        for (uint16_t address = 0x08; address <= 0x77; ++address) {
            esp_err_t result = i2c_master_probe(bus, address, 100);
            if (result == ESP_ERR_NOT_FOUND) {
                ++no_ack;
                continue;
            }
            if (result != ESP_OK) {
                ++errors;
                ESP_LOGW(TAG, "Probe 0x%02x: %s", address, esp_err_to_name(result));
                continue;
            }
            ++found;
            ESP_LOGI(TAG, "ACK at 0x%02x (address alone does not identify a device)", address);
            if (address == 0x68 || address == 0x69) {
                const i2c_device_config_t device_config = {
                    .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                    .device_address = address,
                    .scl_speed_hz = 100000,
                };
                i2c_master_dev_handle_t device;
                ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &device_config, &device));
                const uint8_t reg = 0x75;
                uint8_t identity = 0;
                result = i2c_master_transmit_receive(device, &reg, 1, &identity, 1, 100);
                if (result == ESP_OK) {
                    ESP_LOGI(TAG, "0x%02x register 0x75 WHO_AM_I=0x%02x", address, identity);
                } else {
                    ESP_LOGW(TAG, "0x%02x identity read failed: %s", address, esp_err_to_name(result));
                }
                ESP_ERROR_CHECK(i2c_master_bus_rm_device(device));
            }
        }
        ESP_LOGI(TAG, "Scan %u totals: ack=%u no_ack=%u transport_errors=%u", pass, found, no_ack, errors);
        if (pass < 3) vTaskDelay(pdMS_TO_TICKS(1000));
    }
    ESP_ERROR_CHECK(i2c_del_master_bus(bus));
    ESP_LOGI(TAG, "Identification finished; sensor registers were not configured. Unplug USB before wiring checks.");
}
