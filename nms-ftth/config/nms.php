<?php

return [
    'display_timezone' => env('NMS_DISPLAY_TIMEZONE', 'Asia/Jakarta'),
    'device_integration_enabled' => (bool) env('NMS_DEVICE_INTEGRATION_ENABLED', false),
    'device_write_enabled' => (bool) env('NMS_DEVICE_WRITE_ENABLED', false),
    'remote_console_enabled' => (bool) env('NMS_REMOTE_CONSOLE_ENABLED', false),
    'remote_max_sessions' => (int) env('NMS_REMOTE_MAX_SESSIONS', 1),
    'demo_mode' => (bool) env('NMS_DEMO_MODE', false),
    'mock_driver_enabled' => (bool) env('NMS_MOCK_DRIVER_ENABLED', false),
];
