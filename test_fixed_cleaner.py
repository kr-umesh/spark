#!/usr/bin/env python3
"""
Test script for the fixed JSON Data Cleaner function
"""

import os
import sys
import tempfile
import shutil
import json

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from app_no_spark import clean_json_no_spark
    print("✓ Successfully imported app_no_spark module")
except ImportError as e:
    print(f"✗ Failed to import app_no_spark module: {e}")
    sys.exit(1)

def test_clean_json():
    """Test the clean_json_no_spark function with sample data"""
    # Create temporary directories for testing
    test_dir = tempfile.mkdtemp()
    input_dir = os.path.join(test_dir, "input")
    output_dir = os.path.join(test_dir, "output")
    
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    # Sample messy JSON data with lists
    sample_data = {
        "users": [
            {
                "id": 1,
                "firstName": "John",
                "lastName": "Doe",
                "contactInfo": {
                    "email": "john@example.com",
                    "phone": None
                },
                "preferences": {
                    "newsletter": True,
                    "notifications": False
                },
                "tags": ["developer", "python", "web"]
            },
            {
                "id": 2,
                "firstName": "Jane",
                "lastName": "Smith",
                "contactInfo": {
                    "email": "jane@example.com",
                    "phone": "123-456-7890"
                },
                "preferences": {
                    "newsletter": None,
                    "notifications": True
                },
                "tags": ["designer", "ui", "ux"]
            }
        ],
        "metadata": {
            "version": "1.0",
            "timestamp": "2023-01-01T00:00:00Z"
        }
    }
    
    # Write sample data to input file
    input_file = os.path.join(input_dir, "sample.json")
    with open(input_file, "w") as f:
        json.dump(sample_data, f, indent=2)
    
    # Output file path
    output_file = os.path.join(output_dir, "cleaned.json")
    
    try:
        # Test the clean_json_no_spark function
        print("Testing clean_json_no_spark function...")
        clean_json_no_spark(input_file, output_file, "json")
        
        # Check if output file was created
        if os.path.exists(output_file):
            print("✓ clean_json_no_spark function executed successfully")
            print(f"✓ Output file created at {output_file}")
            
            # Try to read the output file
            try:
                # Find the actual output file (pandas adds extra suffixes sometimes)
                actual_output_file = None
                for file in os.listdir(output_dir):
                    if file.startswith("cleaned.json"):
                        actual_output_file = os.path.join(output_dir, file)
                        break
                
                if actual_output_file and os.path.exists(actual_output_file):
                    with open(actual_output_file, "r") as f:
                        content = f.read()
                        if content:
                            print("✓ Output file contains data")
                            print("Sample of cleaned data:")
                            print(content[:500] + "..." if len(content) > 500 else content)
                        else:
                            print("⚠ Output file is empty")
                else:
                    print("⚠ Could not find output file")
                    
            except Exception as e:
                print(f"⚠ Could not read output file: {e}")
        else:
            # Check if file was created with a different name
            output_files = os.listdir(output_dir)
            if output_files:
                print(f"ℹ Output files found: {output_files}")
                for file in output_files:
                    print(f"  - {file}")
            else:
                print("✗ Output file was not created")
            
    except Exception as e:
        print(f"✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up temporary directories
        shutil.rmtree(test_dir)
        print("Cleaned up temporary test directories")

if __name__ == "__main__":
    print("Running JSON Data Cleaner test...")
    test_clean_json()
    print("Test completed.")