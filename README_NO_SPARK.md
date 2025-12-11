# JSON Data Cleaner Web App (No Spark Version)

A web-based application that cleans, flattens, and standardizes messy JSON data. Users can upload JSON files, process them (using pandas instead of Apache Spark), and download cleaned data in JSON or CSV format.

## Features

- Upload messy JSON files through a web interface
- Clean data using pandas (flatten nested structures, remove nulls, standardize column names)
- Preview cleaned data directly in the browser without downloading
- Download cleaned data as JSON or CSV
- Simple and intuitive web UI

## Folder Structure

```
├── backend/
│   ├── app.py              # Original Flask backend (requires Spark)
│   └── app_no_spark.py     # Flask backend using pandas (no Spark required)
├── frontend/
│   └── index.html          # Web user interface
├── uploads/                # Temporary folder for uploaded files
├── cleaned/                # Folder for cleaned output files
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Prerequisites

1. Python 3.7 or higher
2. pip (Python package installer)

## Installation

1. Clone or download this repository

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask backend server (no Spark required):
   ```bash
   python backend/app_no_spark.py
   ```

2. Access the web interface at `http://localhost:5000`

## How It Works

### Frontend
- Simple HTML/CSS/JavaScript interface
- File upload functionality
- AJAX calls to backend APIs
- Preview cleaned data directly in browser
- Download link for cleaned files

### Backend (Flask with Pandas)
- Handles file uploads and stores them temporarily
- Processes data using pandas instead of Spark
- Provides preview functionality for cleaned data
- Manages file downloads
- RESTful API endpoints:
  - `POST /upload` - Upload JSON file
  - `POST /process/<file_id>` - Process file with pandas
  - `GET /preview/<file_id>` - Preview cleaned file content
  - `GET /download/<file_id>` - Download cleaned file

### Data Processing
The application performs these operations:
1. Loads JSON into pandas DataFrame
2. Flattens nested JSON structures
3. Removes null or empty fields
4. Standardizes column names to snake_case
5. Removes duplicate rows
6. Outputs cleaned data as JSON or CSV

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve the main web page |
| `/upload` | POST | Upload a JSON file |
| `/process/<file_id>` | POST | Process uploaded file with pandas |
| `/preview/<file_id>` | GET | Preview cleaned file content |
| `/download/<file_id>` | GET | Download cleaned file |

## Data Cleaning Process

1. **Flattening**: Nested JSON structures are flattened into a tabular format
2. **Null Removal**: Columns containing only null values are removed
3. **Column Standardization**: Column names are converted to snake_case
4. **Duplicate Removal**: Duplicate rows are removed from the dataset

## Using the Test Data

You can use the provided `test_messy_data.json` file to test the application:

1. Click the upload area on the web interface
2. Select `test_messy_data.json`
3. Click "Clean Data"
4. Click "Preview Data" to see the cleaned data in your browser
5. Click "Download Cleaned File" to download the file

## Example Output

An example of cleaned JSON data can be found in `example_cleaned_output.json`. 
The cleaned data will have:
- Flattened nested structures (e.g., `contactInfo.email` becomes `contact_info_email`)
- Standardized column names in snake_case
- Lists converted to string representations
- Null values preserved where appropriate
- Duplicate rows removed

## Troubleshooting

1. **Port already in use**: Change the port in `app_no_spark.py` (line near the bottom)
2. **Permission errors**: Check folder permissions for uploads/ and cleaned/ directories
3. **Memory issues**: For very large files, consider increasing system memory

## License

This project is open source and available under the MIT License.