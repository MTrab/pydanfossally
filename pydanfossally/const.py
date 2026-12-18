"""Ally specific consts."""

THERMOSTAT_MODE_AUTO = "hot"
THERMOSTAT_MODE_MANUAL = "manual"
THERMOSTAT_MODE_OFF = "pause"

SETPOINT_CODES = {
    "manual_mode_fast",
    "at_home_setting",
    "leaving_home_setting",
    "pause_setting",
    "holiday_setting",
    "temp_set",
}
BOOLEAN_CODES = {
    "window_toggle",
    "switch",
    "switch_state",
    "heat_supply_request",
    "mounting_mode_active",
    "heat_available",
    "load_balance_enable",
    "radiator_covered",
}
PASSTHROUGH_CODES = {
    "window_state_info",
    "child_lock",
    "mode",
    "work_state",
    "load_balance_enable",
    "fault",
    "sw_error_code",
    "ctrl_alg",
    "adaptation_runstatus",
    "SetpointChangeSource",
}

LOW_PRIORITY_DEVICE_TYPES = {
    "danfoss ally boiler relay",
    "danfoss ally gateway",
}

MODE_TO_SETPOINT_CODE = {
    "at_home": "at_home_setting",
    "home": "at_home_setting",
    "leaving_home": "leaving_home_setting",
    "away": "leaving_home_setting",
    "pause": "pause_setting",
    "manual": "manual_mode_fast",
    "holiday": "holiday_setting",
    "holiday_sat": "at_home_setting",
}

# Zigbee int16 "invalid value" marker (0x8000). Thermostats that never had an
# external room sensor can report it for the external temperature codes.
INVALID_TEMPERATURE_RAW = -32768
# Value the library exposes when no external temperature is set
# (same as the documented "disable" writes of -8000 / -800).
EXTERNAL_TEMPERATURE_DISABLED = -80.0

REFRESH_DEVICE_CONCURRENCY = 5
REFRESH_DEVICE_MIN_INTERVAL = 0.10
