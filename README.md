# JSON Data Cleaner Web App

A web-based application that uses Apache Spark to clean, flatten, and standardize messy JSON data. Users can upload JSON files, process them with Spark, and download cleaned data in JSON or CSV format.

## Features

- Upload messy JSON files through a web interface
- Clean data using Apache Spark (flatten nested structures, remove nulls, standardize column names)
- Download cleaned data as JSON or CSV
- Simple and intuitive web UI

## Folder Structure

```
├── backend/
│   └── app.py              # Flask backend application
├── frontend/
│   └── index.html          # Web user interface
├── spark/
│   └── cleaner.py          # Spark data cleaning pipeline
├── uploads/                # Temporary folder for uploaded files
├── cleaned/                # Folder for cleaned output files
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Prerequisites

1. Python 3.7 or higher
2. Apache Spark installed and configured
3. Java 8 or higher (required for Spark)
4. pip (Python package installer)

## Installation

1. Clone or download this repository

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Ensure Spark is installed and `spark-submit` is available in your PATH

## Running the Application

1. Start the Flask backend server:
   ```bash
   python backend/app.py
   ```

2. Access the web interface at `http://localhost:5000`

## Using the Spark Cleaner Directly

You can also run the Spark cleaner script directly:

```bash
spark-submit spark/cleaner.py <input_path> <output_path> [format]
```

Example:
```bash
spark-submit spark/cleaner.py data/input.json data/output.json json
spark-submit spark/cleaner.py data/input.json data/output.csv csv
```

## How It Works

### Frontend
- Simple HTML/CSS/JavaScript interface
- File upload functionality
- AJAX calls to backend APIs
- Download link for cleaned files

### Backend (Flask)
- Handles file uploads and stores them temporarily
- Calls Spark processing script via subprocess
- Manages file downloads
- RESTful API endpoints:
  - `POST /upload` - Upload JSON file
  - `POST /process/<file_id>` - Process file with Spark
  - `GET /download/<file_id>` - Download cleaned file

### Spark Processing
The [cleaner.py](spark/cleaner.py) script performs these operations:
1. Loads JSON into Spark DataFrame
2. Flattens nested JSON structures
3. Removes null or empty fields
4. Standardizes column names to snake_case
5. Removes duplicate rows
6. Infers schema automatically
7. Outputs cleaned data as JSON or CSV

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve the main web page |
| `/upload` | POST | Upload a JSON file |
| `/process/<file_id>` | POST | Process uploaded file with Spark |
| `/download/<file_id>` | GET | Download cleaned file |

## Data Cleaning Process

1. **Flattening**: Nested JSON structures are flattened into a tabular format
2. **Null Removal**: Columns containing only null values are removed
3. **Column Standardization**: Column names are converted to snake_case
4. **Duplicate Removal**: Duplicate rows are removed from the dataset
5. **Schema Inference**: Spark automatically infers the schema of the JSON data

## Customization

You can customize the cleaning process by modifying the [cleaner.py](spark/cleaner.py) script:
- Add additional data transformations
- Modify the flattening logic
- Change column naming conventions
- Add data validation steps

## Troubleshooting

1. **Spark not found**: Ensure `spark-submit` is in your PATH
2. **Java errors**: Verify Java 8+ is installed and JAVA_HOME is set
3. **Permission errors**: Check folder permissions for uploads/ and cleaned/ directories
4. **Memory issues**: Adjust Spark configuration in cleaner.py for large files

## License

This project is open source and available under the MIT License.