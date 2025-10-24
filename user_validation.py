import re
from datetime import datetime

class UserValidation:
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validates if the provided email is in a proper format."""
        if email is None:
            return False
        
        if not email or email.strip() == "":
            return False
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_username(username: str) -> bool:
        """Validates username (3-20 chars, letters/numbers/underscore only)."""
        if username is None:
            return False
        
        if len(username) < 3 or len(username) > 20:
            return False
        
        pattern = r'^[a-zA-Z0-9_]+$'
        return bool(re.match(pattern, username))
    
    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        """Validates Egyptian phone number (starts with 010, 011, 012, 015 or 20 10,20 11,20 12,20 15 - 11 digits total or 12 if it starts with 2)."""
        if phone is None:
            return False
        
        if not phone or phone.strip() == "":
            return False
        
        phone = phone.strip()
        
        if not phone.isdigit():
            return False
        if len(phone) == 11:
            valid_prefixes = ['010', '011', '012', '015']
            return phone[:3] in valid_prefixes
        
        elif len(phone) == 12:
            valid_prefixes = ['2010', '2011', '2012', '2015']
            return phone[:4] in valid_prefixes
        
        return False
    
    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        """Validates Egyptian national ID (14 digits with valid date and governorate code)."""
        if national_id is None:
            return False
        
        if not national_id or national_id.strip() == "":
            return False
        
        if len(national_id) != 14 or not national_id.isdigit():
            return False
        
        century_code = national_id[0]
        year = national_id[1:3]
        month = national_id[3:5]
        day = national_id[5:7]
        governorate_code = national_id[7:9]
        
        # Validate century code 
        if century_code not in ['2', '3']:
            return False
        if not (1 <= int(month) <= 12):
            return False

        if not (1 <= int(day) <= 31):
            return False
        gov_code = int(governorate_code)
        if not (1 <= gov_code <= 88):
            return False
        
        return True