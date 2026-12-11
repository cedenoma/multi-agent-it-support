
import re


# Curated official manufacturer support pages
SUPPORT_LINKS = {
    "epson": "https://epson.com/Support/sl/s",
    "microsoft": "https://support.microsoft.com/",
    "hp": "https://support.hp.com/",
    "dell": "https://www.dell.com/support/home/",
    "lenovo": "https://support.lenovo.com/",
    "brother": "https://support.brother.com/",
    "canon": "https://www.usa.canon.com/support",
    "apple": "https://support.apple.com/",
    "intel": "https://www.intel.com/content/www/us/en/support.html",
    "amd": "https://www.amd.com/en/support",
    "nvidia": "https://www.nvidia.com/en-us/support/",
    "asus": "https://www.asus.com/support/",
    "acer": "https://www.acer.com/us-en/support",
    "samsung": "https://www.samsung.com/us/support/",
    "ubuntu": "https://ubuntu.com/support",
    "mozilla": "https://support.mozilla.org/",
    "google": "https://support.google.com/",
    "tp-link": "https://www.tp-link.com/us/support/",
    "netgear": "https://www.netgear.com/support/",
    "cisco": "https://www.cisco.com/c/en/us/support/index.html"
}


# Common manufacturer and product aliases
MANUFACTURER_ALIASES = {
    "windows": "microsoft",
    "surface": "microsoft",
    "macbook": "apple",
    "macos": "apple",
    "iphone": "apple",
    "ipad": "apple",
    "ecotank": "epson",
    "thinkpad": "lenovo",
    "firefox": "mozilla",
    "geforce": "nvidia",
    "radeon": "amd",
    "tp link": "tp-link"
}


def retrieve_support_link(manufacturer):
    """Return a curated official support resource."""

    if not isinstance(manufacturer, str):
        manufacturer = ""

    manufacturer = manufacturer.lower().strip()

    manufacturer = MANUFACTURER_ALIASES.get(
        manufacturer, manufacturer
    )

    url = SUPPORT_LINKS.get(manufacturer)

    if url:
        return {
            "found": True,
            "manufacturer": manufacturer,
            "url": url,
            "source": "curated_support_directory",
            "live_verified": False
        }

    return {
        "found": False,
        "manufacturer": manufacturer,
        "url": None,
        "message": (
            "No curated support link is available. "
            "Please confirm the manufacturer."
        )
    }


def identify_manufacturer(text):
    """Identify a supported manufacturer from user input."""

    if not isinstance(text, str):
        return None

    text = text.lower()

    for manufacturer in SUPPORT_LINKS:
        pattern = r"\b" + re.escape(manufacturer) + r"\b"

        if re.search(pattern, text):
            return manufacturer

    for alias, manufacturer in MANUFACTURER_ALIASES.items():
        pattern = r"\b" + re.escape(alias) + r"\b"

        if re.search(pattern, text):
            return manufacturer

    return None
