import unittest

from sl_validators import validate_phone

class TestValidatePhone(unittest.TestCase):
    def test_valid_local_number(self):
        self.assertTrue(validate_phone("0771234567"))
        
    def test_valid_international_number(self):
        self.assertTrue(validate_phone("+94771234567"))
        
    def test_invalid_number(self):
        self.assertFalse(validate_phone("1234567"))
    
    def test_non_string_value(self):
        self.assertFalse(validate_phone(None))
    
    
if __name__ == "__main__":
    unittest.main()