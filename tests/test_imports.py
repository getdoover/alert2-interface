"""
Basic tests for an application.

This ensures all modules are importable and that the config is valid.
"""

def test_import_app():
    from alert2_interface.application import Alert2InterfaceApplication
    assert Alert2InterfaceApplication

def test_config():
    from alert2_interface.app_config import Alert2InterfaceConfig

    config = Alert2InterfaceConfig()
    assert isinstance(config.to_dict(), dict)

def test_ui():
    from alert2_interface.app_ui import Alert2InterfaceUI
    assert Alert2InterfaceUI

def test_state():
    from alert2_interface.app_state import Alert2InterfaceState
    assert Alert2InterfaceState