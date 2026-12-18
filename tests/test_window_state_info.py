"""Tests for parsing the external window state."""

from pydanfossally import parse_device_data


def test_external_window_state_is_distinct_from_detected_window_state() -> None:
    """Expose the external input independently of native window detection."""
    device = parse_device_data(
        {
            "id": "thermostat",
            "status": [
                {"code": "window_state", "value": "open"},
                {"code": "window_state_info", "value": "close"},
            ],
        }
    )

    assert device["window_open"] is True
    assert device["window_state_info"] == "close"
