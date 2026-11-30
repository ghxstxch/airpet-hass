from __future__ import annotations

from datetime import timedelta

from homeassistant.const import Platform

DOMAIN = "ubpet"
DEFAULT_SCAN_INTERVAL = timedelta(minutes=3)

try:
    from .secrets import (
        APP_ID as DEFAULT_APP_ID,
        APP_KEY as DEFAULT_APP_KEY,
        BASE_URL as DEFAULT_BASE_URL,
        PRODUCT as DEFAULT_PRODUCT,
    )
except ImportError:
    DEFAULT_APP_ID = ""
    DEFAULT_APP_KEY = ""
    DEFAULT_BASE_URL = ""
    DEFAULT_PRODUCT = ""

CONF_APP_KEY = "app_key"
CONF_APP_ID = "app_id"
CONF_AREA_CODE = "area_code"
CONF_COUNTRY = "country"
CONF_DEVICE_ID = "device_id"
CONF_BASE_URL = "base_url"
CONF_PRODUCT = "product"

EU_BASE_URL = "https://apis-eu.airrobo-home.com"
RUSSIA_BASE_URL = "https://apis-ru.airrobo-home.com"
US_BASE_URL = "https://apis.airrobo-home.com"

# US / global "AIR PET" app credentials (com.ubtrobot.airpet), published by
# Shenzhen Yibai. These are app-level identifiers extracted from the shipping
# APK; they are not personal secrets. app_key is used only to build the local
# MD5 request signature, exactly as the EU app does. product is the UBT
# product id (EU uses appId[:5]); it is not sent during login, only on later
# device-data calls, so a wrong value still lets sign-in succeed.
US_APP_ID = "333767116"
US_APP_KEY = "8d7bd6fcd0de427f80aa7cfb92288f48"
US_PRODUCT = "33376"

# Countries served by the US / global endpoint.
US_COUNTRIES = ("US",)

# Countries returned by the UPET 2.1.14 region map for the European app,
# plus the US / global region.
EU_COUNTRIES = (
    "AL", "AD", "AT", "BY", "BH", "BE", "BA", "BG", "HR", "CY", "CZ",
    "DK", "EE", "FO", "FI", "FR", "GE", "DE", "GI", "GR", "HU", "IS",
    "IE", "IT", "KW", "XK", "LV", "LI", "LT", "LU", "MT", "MD", "MC",
    "ME", "NL", "MK", "NO", "PT", "PL", "QA", "RO", "RU", "SE", "CH",
    "SA", "SM", "RS", "SK", "SI", "ES", "TR", "UA", "GB", "AE", "VA",
)
SUPPORTED_COUNTRIES = US_COUNTRIES + EU_COUNTRIES


def base_url_for_country(country: str) -> str:
    """Return the vendor API endpoint used by the mobile app for a country."""
    c = (country or "").upper()
    if c in US_COUNTRIES:
        return US_BASE_URL
    return RUSSIA_BASE_URL if c == "RU" else EU_BASE_URL


def creds_for_country(country: str) -> dict[str, str]:
    """Return host + app credentials for a country.

    US/global uses the AIR PET app's own appId/appKey/product; every other
    country uses the EU app values bundled via secrets.py.
    """
    c = (country or "").upper()
    if c in US_COUNTRIES:
        # Test: US/global host with the EU app's bundled identity. The US
        # "AIR PET" app's own appId/appKey (US_APP_ID/US_APP_KEY) are
        # obfuscated in-app and the extracted candidate was rejected by the
        # server (code 2013), so fall back to the shared-backend hypothesis.
        return {
            "base_url": US_BASE_URL,
            "app_id": DEFAULT_APP_ID,
            "app_key": DEFAULT_APP_KEY,
            "product": DEFAULT_PRODUCT,
        }
    return {
        "base_url": base_url_for_country(c),
        "app_id": DEFAULT_APP_ID,
        "app_key": DEFAULT_APP_KEY,
        "product": DEFAULT_PRODUCT,
    }


PLATFORMS = [
    Platform.SENSOR,
    Platform.BINARY_SENSOR,
    Platform.NUMBER,
    Platform.SWITCH,
    Platform.TIME,
    Platform.SELECT,
    Platform.BUTTON,
]
