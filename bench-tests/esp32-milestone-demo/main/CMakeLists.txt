idf_component_register(SRCS "main.c"
    INCLUDE_DIRS "." "../../esp32-mpu6050/main"
    REQUIRES esp_driver_i2c esp_driver_gpio esp_driver_ledc esp_driver_uart esp_timer)
