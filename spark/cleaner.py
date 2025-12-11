"""
JSON Data Cleaner using Apache Spark
This module provides functions to clean, flatten, and standardize JSON data using PySpark.
"""

import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, regexp_replace, lower, when, isnan, isnull
from pyspark.sql.types import StructType
import re
import os


def flatten_df(nested_df):
    """
    Flatten a nested DataFrame by extracting all nested fields
    
    Args:
        nested_df: PySpark DataFrame with nested structure
        
    Returns:
        Flattened PySpark DataFrame
    """
    flat_cols = []
    nested_cols = []
    
    for field in nested_df.schema.fields:
        if isinstance(field.dataType, StructType):
            nested_cols.append(field.name)
        else:
            flat_cols.append(field.name)
    
    # Select all flat columns
    flat_df = nested_df.select([col(c) for c in flat_cols])
    
    # Process nested columns
    for nested_col in nested_cols:
        nested_fields = nested_df.select(f"{nested_col}.*").columns
        for field in nested_fields:
            flat_df = flat_df.withColumn(f"{nested_col}_{field}", col(f"{nested_col}.{field}"))
    
    # Drop original nested columns
    for nested_col in nested_cols:
        if nested_col in flat_df.columns:
            flat_df = flat_df.drop(nested_col)
    
    return flat_df


def snake_case_column_names(df):
    """
    Convert column names to snake_case
    
    Args:
        df: PySpark DataFrame
        
    Returns:
        PySpark DataFrame with snake_case column names
    """
    for column in df.columns:
        # Convert to snake_case
        snake_case_name = re.sub(r'(?<!^)(?=[A-Z])', '_', column).lower()
        snake_case_name = re.sub(r'[^a-zA-Z0-9_]', '_', snake_case_name)
        snake_case_name = re.sub(r'_+', '_', snake_case_name)
        snake_case_name = snake_case_name.strip('_')
        
        # Rename column if needed
        if snake_case_name != column:
            df = df.withColumnRenamed(column, snake_case_name)
    
    return df


def remove_null_columns(df):
    """
    Remove columns that contain only null values
    
    Args:
        df: PySpark DataFrame
        
    Returns:
        PySpark DataFrame with null-only columns removed
    """
    # Check each column for null values
    null_columns = []
    
    for column in df.columns:
        null_count = df.filter(col(column).isNull() | isnan(col(column))).count()
        total_count = df.count()
        
        # If all values are null, mark for removal
        if null_count == total_count:
            null_columns.append(column)
    
    # Remove null columns
    for column in null_columns:
        df = df.drop(column)
    
    return df


def clean_json(input_path, output_path, output_format="json"):
    """
    Main function to clean JSON data using Apache Spark
    
    Args:
        input_path: Path to the input JSON file
        output_path: Path to save the cleaned output
        output_format: Output format ("json" or "csv")
        
    Returns:
        None
    """
    # Create Spark session
    spark = SparkSession.builder \
        .appName("JSON Data Cleaner") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()
    
    try:
        # Load JSON data
        print(f"Loading JSON data from {input_path}")
        df = spark.read.json(input_path)
        
        # Display original schema
        print("Original Schema:")
        df.printSchema()
        
        # Flatten nested structures
        print("Flattening nested structures...")
        flattened_df = flatten_df(df)
        
        # Remove null columns
        print("Removing null columns...")
        cleaned_df = remove_null_columns(flattened_df)
        
        # Standardize column names to snake_case
        print("Standardizing column names...")
        cleaned_df = snake_case_column_names(cleaned_df)
        
        # Remove duplicate rows
        print("Removing duplicate rows...")
        cleaned_df = cleaned_df.dropDuplicates()
        
        # Display final schema
        print("Final Schema:")
        cleaned_df.printSchema()
        
        # Save cleaned data
        print(f"Saving cleaned data to {output_path}")
        
        if output_format.lower() == "csv":
            # For CSV, we need to handle complex types
            cleaned_df.coalesce(1).write.mode("overwrite").option("header", "true").csv(output_path)
        else:
            # Save as JSON
            cleaned_df.coalesce(1).write.mode("overwrite").json(output_path)
        
        print("Data cleaning completed successfully!")
        
    except Exception as e:
        print(f"Error during data cleaning: {str(e)}")
        raise e
    finally:
        # Stop Spark session
        spark.stop()


if __name__ == "__main__":
    # Handle command line arguments
    if len(sys.argv) < 3:
        print("Usage: spark-submit cleaner.py <input_path> <output_path> [format]")
        print("Format: json (default) or csv")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    output_format = sys.argv[3] if len(sys.argv) > 3 else "json"
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Clean the JSON data
    clean_json(input_path, output_path, output_format)