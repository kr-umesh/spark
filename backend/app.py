"""
Flask Backend for JSON Data Cleaner Web App
Handles file uploads, Spark processing, and file downloads.
"""

import os
import uuid
from flask import Flask, request, jsonify, send_file, render_template
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import subprocess
import json
import shutil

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
    """Process uploaded file with Spark"""
    try:
        # Validate file ID
        if not file_id:
            return jsonify({'error': 'File ID is required'}), 400
        
        # Find the uploaded file
        uploaded_files = os.listdir(app.config['UPLOAD_FOLDER'])
        file_path = None
        original_filename = None
        
        for filename in uploaded_files:
            if filename.startswith(file_id):
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                original_filename = filename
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
        
        # Run Spark cleaner script
        spark_script = os.path.join(os.path.dirname(__file__), '..', 'spark', 'cleaner.py')
        cmd = [
            'spark-submit',
            spark_script,
            file_path,
            output_path,
            output_format
        ]
        
        print(f"Running Spark command: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            error_msg = f"Spark processing failed: {result.stderr}"
            print(error_msg)
            return jsonify({'error': error_msg}), 500
        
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