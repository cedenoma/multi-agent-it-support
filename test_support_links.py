
import unittest

from support_links import (
    retrieve_support_link,
    identify_manufacturer
)


class TestSupportLinks(unittest.TestCase):

    def test_epson_support(self):
        result = retrieve_support_link("epson")
        self.assertTrue(result["found"])
        self.assertEqual(
            result["url"],
            "https://epson.com/Support/sl/s"
        )

    def test_microsoft_support(self):
        result = retrieve_support_link("microsoft")
        self.assertTrue(result["found"])
        self.assertEqual(
            result["url"],
            "https://support.microsoft.com/"
        )

    def test_case_insensitive(self):
        result = retrieve_support_link("EPSON")
        self.assertTrue(result["found"])

    def test_product_alias(self):
        result = retrieve_support_link("thinkpad")
        self.assertEqual(result["manufacturer"], "lenovo")
        self.assertTrue(result["found"])

    def test_unknown_manufacturer(self):
        result = retrieve_support_link("unknownbrand")
        self.assertFalse(result["found"])
        self.assertIsNone(result["url"])

    def test_invalid_input(self):
        result = retrieve_support_link(None)
        self.assertFalse(result["found"])

    def test_manufacturer_identification(self):
        result = identify_manufacturer(
            "I need drivers for my Epson ET-2850 printer."
        )
        self.assertEqual(result, "epson")

    def test_alias_identification(self):
        result = identify_manufacturer(
            "I need help with my MacBook."
        )
        self.assertEqual(result, "apple")

    def test_unknown_manufacturer_identification(self):
        result = identify_manufacturer(
            "My computer is running slowly."
        )
        self.assertIsNone(result)

    def test_verification_status(self):
        result = retrieve_support_link("epson")
        self.assertFalse(result["live_verified"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
