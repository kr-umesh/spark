#!/usr/bin/env python3
"""
Test script for the JSON Data Cleaner Spark module
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path

# Add the spark directory to the path so we can import the cleaner module
sys.path.append(os.path.join(os.path.dirname(__file__), 'spark'))

try:
    from spark.cleaner import clean_json
    print("✓ Successfully imported cleaner module")
except ImportError as e:
    print(f"✗ Failed to import cleaner module: {e}")
    sys.exit(1)

def test_clean_json():
    """Test the clean_json function with sample data"""
    # Create temporary directories for testing
    test_dir = tempfile.mkdtemp()
    input_dir = os.path.join(test_dir, "input")
    output_dir = os.path.join(test_dir, "output")
    
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    # Sample messy JSON data
    sample_data = '''{
        "users": [
            {
                "id": 1,
                "firstName": "John",
                "lastName": "Doe",
                "contactInfo": {
                    "email": "john@example.com",
                    "phone": null
                },
                "preferences": {
                    "newsletter": true,
                    "notifications": false
                }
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
                    "newsletter": null,
                    "notifications": true
                }
            }
        ],
        "metadata": {
            "version": "1.0",
            "timestamp": "2023-01-01T00:00:00Z"
        }
    }'''
    
    # Write sample data to input file
    input_file = os.path.join(input_dir, "sample.json")
    with open(input_file, "w") as f:
        f.write(sample_data)
    
    # Output file path
    output_file = os.path.join(output_dir, "cleaned.json")
    
    try:
        # Test the clean_json function
        print("Testing clean_json function...")
        clean_json(input_file, output_file, "json")
        
        # Check if output file was created
        if os.path.exists(output_file):
            print("✓ clean_json function executed successfully")
            print(f"✓ Output file created at {output_file}")
            
            # List contents of output directory
            output_files = os.listdir(output_dir)
            print(f"Output directory contents: {output_files}")
            
            # Try to read the output file
            try:
                # Find the actual output file (Spark adds extra suffixes)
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
                        else:
                            print("⚠ Output file is empty")
                else:
                    print("⚠ Could not find output file")
                    
            except Exception as e:
                print(f"⚠ Could not read output file: {e}")
        else:
            print("✗ Output file was not created")
            
    except Exception as e:
        print(f"✗ Error during testing: {e}")
    finally:
        # Clean up temporary directories
        shutil.rmtree(test_dir)
        print("Cleaned up temporary test directories")

if __name__ == "__main__":
    print("Running JSON Data Cleaner test...")
    test_clean_json()
    print("Test completed.")