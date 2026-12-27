import unittest

from sl_validators import validate_phone, parse_phone


class TestValidatePhone(unittest.TestCase):
    def test_valid_local_number(self):
        self.assertTrue(validate_phone("0771234567"))

    def test_valid_international_number_with_plus(self):
        self.assertTrue(validate_phone("+94771234567"))

    def test_valid_international_number_without_plus(self):
        self.assertTrue(validate_phone("94771234567"))

    def test_number_with_too_few_digits(self):
        self.assertFalse(validate_phone("077123456"))

    def test_number_with_too_many_digits(self):
        self.assertFalse(validate_phone("07712345678"))

    def test_wrong_country_code(self):
        self.assertFalse(validate_phone("+91771234567"))

    def test_letters_in_number(self):
        self.assertFalse(validate_phone("0771234abc"))

    def test_non_string_value(self):
        self.assertFalse(validate_phone(None))
        
class TestParsePhone(unittest.TestCase):
    def test_format_local_number(self):
        self.assertEqual(
            parse_phone("077-1234567"),
            {"valid": True, "formatted": "+94 77 123 4567"},
        )

    def test_format_international_number(self):
        self.assertEqual(
            parse_phone("+94 77 123 4567"),
            {"valid": True, "formatted": "+94 77 123 4567"},
        )

    def test_format_international_number_without_plus(self):
        self.assertEqual(
            parse_phone("94771234567"),
            {"valid": True, "formatted": "+94 77 123 4567"},
        )

    def test_invalid_number(self):
        self.assertEqual(
            parse_phone("12345"),
            {"valid": False, "formatted": None},
        )

    def test_non_string_value(self):
        self.assertEqual(
            parse_phone(None),
            {"valid": False, "formatted": None},
        )

    def test_reject_repeated_hyphens(self):
        self.assertEqual(
            parse_phone("0---77-1234567"),
            {"valid": False, "formatted": None},
        )
        
    def test_reject_mixed_repeated_separators(self):
        self.assertEqual(
            parse_phone("0- -77-1234567"),
            {"valid": False, "formatted": None},
        )

    def test_reject_leading_and_trailing_hyphens(self):
        for number in ("-0771234567", "0771234567-"):
            with self.subTest(number=number):
                self.assertEqual(
                    parse_phone(number),
                    {"valid": False, "formatted": None},
                )

    def test_accept_supported_formats(self):
        numbers = (
            "0771234567",
            "077-1234567",
            "077 123 4567",
            "+94771234567",
            "+94 77 123 4567",
            "94771234567",
        )

        for number in numbers:
            with self.subTest(number=number):
                self.assertEqual(
                    parse_phone(number),
                    {"valid": True, "formatted": "+94 77 123 4567"},
                )
    
if __name__ == "__main__":
    unittest.main()