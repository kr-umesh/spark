#!/usr/bin/env python3
"""
Test script to demonstrate the preview functionality
"""

import os
import json
import requests
import time

# Test data
test_data = {
    "employees": [
        {
            "id": 1,
            "firstName": "John",
            "lastName": "Doe",
            "department": "Engineering",
            "salary": 75000,
            "skills": ["Python", "JavaScript", "SQL"]
        },
        {
            "id": 2,
            "firstName": "Jane",
            "lastName": "Smith",
            "department": "Marketing",
            "salary": 65000,
            "skills": ["SEO", "Content Marketing"]
        }
    ]
}

def test_preview_functionality():
    """Test the preview functionality"""
    print("Testing preview functionality...")
    
    # Save test data to a file
    with open('test_preview.json', 'w') as f:
        json.dump(test_data, f, indent=2)
    
    print("Created test_preview.json file")
    
    # Note: To fully test the preview functionality, you would need to:
    # 1. Upload the file through the web interface
    # 2. Process it
    # 3. Click the preview button
    #
    # Since this is a manual process, we'll just show what the preview would look like
    
    print("\nPreview of cleaned data would look like:")
    print("=" * 50)
    
    # Simulate what the cleaned data would look like
    cleaned_data = [
        {
            "id": 1,
            "first_name": "John",
            "last_name": "Doe",
            "department": "Engineering",
            "salary": 75000,
            "skills": "['Python', 'JavaScript', 'SQL']"
        },
        {
            "id": 2,
            "first_name": "Jane",
            "last_name": "Smith",
            "department": "Marketing",
            "salary": 65000,
            "skills": "['SEO', 'Content Marketing']"
        }
    ]
    
    print(json.dumps(cleaned_data, indent=2))
    print("=" * 50)
    print("\nIn the web interface:")
    print("1. Upload test_preview.json")
    print("2. Click 'Clean Data'")
    print("3. Click 'Preview Data' to see the cleaned data without downloading")
    print("4. Click 'Download Cleaned File' to download the file")

if __name__ == "__main__":
    test_preview_functionality()