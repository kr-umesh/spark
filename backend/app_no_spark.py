"""
Flask Backend for JSON Data Cleaner Web App (No Spark Version)
Handles file uploads, data processing (using pandas), and file downloads.
"""

import os
import uuid
import json
import pandas as pd
from flask import Flask, request, jsonify, send_file
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import re

app = Flask(__name__, static_folder='../frontend', static_url_path='/')

# Configuration
UPLOAD_FOLDER = 'uploads'
CLEANED_FOLDER = 'cleaned'
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max file size
ALLOWED_EXTENSIONS = {'json'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CLEANED_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def flatten_dict(d, parent_key='', sep='_'):
    """
    Flatten a nested dictionary
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            # Convert list to string representation to make it hashable
            items.append((new_key, str(v)))
        else:
            items.append((new_key, v))
    return dict(items)


def snake_case_column_names(df):
    """
    Convert column names to snake_case
    """
    new_columns = {}
    for col in df.columns:
        # Convert to snake_case
        snake_case_name = re.sub(r'(?<!^)(?=[A-Z])', '_', col).lower()
        snake_case_name = re.sub(r'[^a-zA-Z0-9_]', '_', snake_case_name)
        snake_case_name = re.sub(r'_+', '_', snake_case_name)
        snake_case_name = snake_case_name.strip('_')
        new_columns[col] = snake_case_name
    df.rename(columns=new_columns, inplace=True)
    return df


def clean_json_no_spark(input_path, output_path, output_format="json"):
    """
    Clean JSON data using pandas (as alternative to Spark)
    """
    try:
        # Load JSON data
        with open(input_path, 'r') as f:
            data = json.load(f)
        
        # If data is a dictionary with a list inside, extract the list
        if isinstance(data, dict):
            # Try to find the main array/list in the JSON
            for key, value in data.items():
                if isinstance(value, list):
                    data = value
                    break
            # If no list found, wrap the dict in a list
            if isinstance(data, dict):
                data = [data]
        
        # Handle case where data might be a list of dicts or a single dict
        if not isinstance(data, list):
            data = [data]
            
        # Flatten nested structures
        flattened_data = []
        for item in data:
            if isinstance(item, dict):
                flattened_item = flatten_dict(item)
                flattened_data.append(flattened_item)
            else:
                # Handle non-dict items
                flattened_data.append({"value": item})
        
        # Convert to DataFrame
        if not flattened_data:
            # Handle empty data case
            df = pd.DataFrame()
        else:
            df = pd.DataFrame(flattened_data)
        
        # Remove columns with all null values
        df = df.dropna(axis=1, how='all')
        
        # Remove rows with all null values
        df = df.dropna(how='all')
        
        # Standardize column names to snake_case
        df = snake_case_column_names(df)
        
        # Remove duplicate rows
        df = df.drop_duplicates()
        
        # Save cleaned data
        if output_format.lower() == "csv":
            df.to_csv(output_path, index=False)
        else:
            # Convert DataFrame back to JSON
            df.to_json(output_path, orient='records', indent=2)
        
        return True
    except Exception as e:
        print(f"Error during data cleaning: {str(e)}")
        raise e


@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_file('../frontend/index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload"""
    # Check if file is present in request
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    # Check if file is selected
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Check if file type is allowed
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Only JSON files are allowed.'}), 400
    
    try:
        # Generate unique ID for the file
        file_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        file_extension = filename.rsplit('.', 1)[1].lower()
        new_filename = f"{file_id}.{file_extension}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], new_filename)
        
        # Save file
        file.save(file_path)
        
        return jsonify({
            'message': 'File uploaded successfully',
            'file_id': file_id,
            'filename': filename
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Failed to upload file: {str(e)}'}), 500


@app.route('/process/<file_id>', methods=['POST'])
def process_file(file_id):
    """Process uploaded file (using pandas instead of Spark)"""
    try:
        # Validate file ID
        if not file_id:
            return jsonify({'error': 'File ID is required'}), 400
        
        # Find the uploaded file
        uploaded_files = os.listdir(app.config['UPLOAD_FOLDER'])
        file_path = None
        
        for filename in uploaded_files:
            if filename.startswith(file_id):
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                break
        
        if not file_path or not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        # Determine output format (default to JSON)
        output_format = request.args.get('format', 'json').lower()
        if output_format not in ['json', 'csv']:
            output_format = 'json'
        
        # Create output path
        output_filename = f"{file_id}.{output_format}"
        output_path = os.path.join(CLEANED_FOLDER, output_filename)
        
        # Process file with pandas (instead of Spark)
        clean_json_no_spark(file_path, output_path, output_format)
        
        # Return success response
        return jsonify({
            'message': 'File processed successfully',
            'file_id': file_id,
            'filename': output_filename,
            'format': output_format
        }), 200
        
    except Exception as e:
        error_msg = f'Failed to process file: {str(e)}'
        print(error_msg)
        return jsonify({'error': error_msg}), 500


@app.route('/preview/<file_id>')
def preview_file(file_id):
    """Preview cleaned file content"""
    try:
        # Validate file ID
        if not file_id:
            return jsonify({'error': 'File ID is required'}), 400
        
        # Find the cleaned file
        cleaned_files = os.listdir(CLEANED_FOLDER)
        file_path = None
        
        for filename in cleaned_files:
            if filename.startswith(file_id):
                file_path = os.path.join(CLEANED_FOLDER, filename)
                break
        
        if not file_path or not os.path.exists(file_path):
            return jsonify({'error': 'Cleaned file not found'}), 404
        
        # Read file content
        if file_path.endswith('.json'):
            with open(file_path, 'r') as f:
                content = f.read()
            return jsonify({'content': content, 'format': 'json'})
        elif file_path.endswith('.csv'):
            with open(file_path, 'r') as f:
                content = f.read()
            return jsonify({'content': content, 'format': 'csv'})
        else:
            return jsonify({'error': 'Unsupported file format'}), 400
        
    except Exception as e:
        error_msg = f'Failed to preview file: {str(e)}'
        print(error_msg)
        return jsonify({'error': error_msg}), 500


@app.route('/download/<file_id>')
def download_file(file_id):
    """Download cleaned file"""
    try:
        # Validate file ID
        if not file_id:
            return jsonify({'error': 'File ID is required'}), 400
        
        # Find the cleaned file
        cleaned_files = os.listdir(CLEANED_FOLDER)
        file_path = None
        output_filename = None
        
        for filename in cleaned_files:
            if filename.startswith(file_id):
                file_path = os.path.join(CLEANED_FOLDER, filename)
                output_filename = filename
                break
        
        if not file_path or not os.path.exists(file_path):
            return jsonify({'error': 'Cleaned file not found'}), 404
        
        # Determine MIME type based on file extension
        if output_filename.endswith('.json'):
            mimetype = 'application/json'
        elif output_filename.endswith('.csv'):
            mimetype = 'text/csv'
        else:
            mimetype = 'application/octet-stream'
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=output_filename,
            mimetype=mimetype
        )
        
    except Exception as e:
        error_msg = f'Failed to download file: {str(e)}'
        print(error_msg)
        return jsonify({'error': error_msg}), 500


@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(e):
    """Handle file too large error"""
    return jsonify({'error': 'File is too large. Maximum file size is 50MB.'}), 413


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)