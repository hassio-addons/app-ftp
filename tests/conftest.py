"""What FTP needs to start."""

import secrets

import pytest
from pytest_homeassistant_app import AppDefaults

# Not a fixed one, as the app refuses passwords that are known to be leaked
PASSWORD = secrets.token_hex(16)


@pytest.fixture
def app_defaults() -> AppDefaults:
    """It refuses the password that is in the default options."""
    user = {
        "username": "hassio",
        "password": PASSWORD,
        "allow_chmod": False,
        "allow_download": False,
        "allow_upload": False,
        "allow_dirlist": True,
        "addons": False,
        "backup": False,
        "config": False,
        "media": True,
        "share": True,
        "ssl": False,
    }
    return {"options": {"users": [user]}}
