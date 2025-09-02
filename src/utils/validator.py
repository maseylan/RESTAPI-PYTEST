"""Response validation utilities."""

import json
import jsonschema
from typing import Dict, Any, List, Optional
from datetime import datetime


class ResponseValidator:
    """Validate API responses."""
    
    @staticmethod
    def validate_status_code(response, expected_status: int) -> bool:
        """
        Validate response status code.
        
        Args:
            response: Response object
            expected_status: Expected status code
            
        Returns:
            True if status code matches
        """
        return response.status_code == expected_status
    
    @staticmethod
    def validate_json_schema(response_json: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """
        Validate JSON response against schema.
        
        Args:
            response_json: JSON response
            schema: JSON schema
            
        Returns:
            True if valid
            
        Raises:
            jsonschema.ValidationError: If validation fails
        """
        jsonschema.validate(instance=response_json, schema=schema)
        return True
    
    @staticmethod
    def validate_response_time(response, max_time_ms: float) -> bool:
        """
        Validate response time.
        
        Args:
            response: Response object
            max_time_ms: Maximum response time in milliseconds
            
        Returns:
            True if response time is within limit
        """
        response_time_ms = response.elapsed.total_seconds() * 1000
        return response_time_ms <= max_time_ms
    
    @staticmethod
    def validate_headers(response, expected_headers: Dict[str, str]) -> bool:
        """
        Validate response headers.
        
        Args:
            response: Response object
            expected_headers: Expected headers
            
        Returns:
            True if all expected headers present
        """
        for key, value in expected_headers.items():
            if key not in response.headers:
                return False
            if value and response.headers[key] != value:
                return False
        return True
    
    @staticmethod
    def validate_field_exists(response_json: Dict[str, Any], field_path: str) -> bool:
        """
        Validate field exists in response.
        
        Args:
            response_json: JSON response
            field_path: Field path (dot notation)
            
        Returns:
            True if field exists
        """
        fields = field_path.split('.')
        value = response_json
        
        for field in fields:
            if isinstance(value, dict) and field in value:
                value = value[field]
            else:
                return False
        return True
    
    @staticmethod
    def validate_field_value(response_json: Dict[str, Any], field_path: str, expected_value: Any) -> bool:
        """
        Validate field value.
        
        Args:
            response_json: JSON response
            field_path: Field path (dot notation)
            expected_value: Expected value
            
        Returns:
            True if value matches
        """
        fields = field_path.split('.')
        value = response_json
        
        for field in fields:
            if isinstance(value, dict) and field in value:
                value = value[field]
            else:
                return False
        
        return value == expected_value
    
    @staticmethod
    def validate_field_type(response_json: Dict[str, Any], field_path: str, expected_type: type) -> bool:
        """
        Validate field type.
        
        Args:
            response_json: JSON response
            field_path: Field path (dot notation)
            expected_type: Expected type
            
        Returns:
            True if type matches
        """
        fields = field_path.split('.')
        value = response_json
        
        for field in fields:
            if isinstance(value, dict) and field in value:
                value = value[field]
            else:
                return False
        
        return isinstance(value, expected_type)
    
    @staticmethod
    def validate_list_length(response_json: List[Any], min_length: Optional[int] = None, 
                           max_length: Optional[int] = None) -> bool:
        """
        Validate list length.
        
        Args:
            response_json: JSON response (list)
            min_length: Minimum length
            max_length: Maximum length
            
        Returns:
            True if length is within bounds
        """
        length = len(response_json)
        
        if min_length is not None and length < min_length:
            return False
        if max_length is not None and length > max_length:
            return False
        
        return True
    
    @staticmethod
    def validate_date_format(date_string: str, date_format: str = "%Y-%m-%d") -> bool:
        """
        Validate date format.
        
        Args:
            date_string: Date string
            date_format: Expected format
            
        Returns:
            True if format is valid
        """
        try:
            datetime.strptime(date_string, date_format)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_email_format(email: str) -> bool:
        """
        Validate email format.
        
        Args:
            email: Email address
            
        Returns:
            True if format is valid
        """
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_url_format(url: str) -> bool:
        """
        Validate URL format.
        
        Args:
            url: URL string
            
        Returns:
            True if format is valid
        """
        import re
        pattern = r'^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&\/\/=]*)$'
        return bool(re.match(pattern, url))