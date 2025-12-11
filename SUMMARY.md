# JSON Data Cleaner Web App - Summary

Congratulations! You've successfully built a complete JSON Data Cleaner web application using Apache Spark, Flask, and PySpark.

## What Was Built

### 1. Frontend (Web UI)
- **File**: [frontend/index.html](frontend/index.html)
- A responsive web interface with:
  - JSON file upload capability
  - "Clean Data" button
  - Status indicators
  - Download link for cleaned files

### 2. Backend (Flask Server)
- **File**: [backend/app.py](backend/app.py)
- RESTful API with endpoints for:
  - File upload (`/upload`)
  - Spark processing (`/process/<file_id>`)
  - File download (`/download/<file_id>`)
- File management (temporary storage in `uploads/` and `cleaned/` directories)

### 3. Apache Spark Processing Pipeline
- **File**: [spark/cleaner.py](spark/cleaner.py)
- Data cleaning functions:
  - Flatten nested JSON structures
  - Remove null or empty fields
  - Standardize column names to snake_case
  - Remove duplicate rows
  - Support for both JSON and CSV output formats

### 4. Supporting Files
- **Dependencies**: [requirements.txt](requirements.txt)
- **Documentation**: [README.md](README.md) and [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- **Sample Data**: [sample_data.json](sample_data.json) for testing
- **Deployment**: [Dockerfile](Dockerfile) and [docker-compose.yml](docker-compose.yml)
- **Run Scripts**: [run_windows.bat](run_windows.bat) and [run.sh](run.sh) for easy startup

## How to Run the Application

### Option 1: Direct Installation (Recommended for development)

1. **Prerequisites**:
   - Python 3.7+
   - Apache Spark installed with `spark-submit` in PATH
   - Java 8+ (required for Spark)

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Application**:
   ```bash
   python backend/app.py
   ```

4. **Access the Web Interface**:
   Open your browser and go to `http://localhost:5000`

### Option 2: Using Docker (Recommended for production)

1. **Build and Run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

2. **Access the Web Interface**:
   Open your browser and go to `http://localhost:5000`

### Option 3: Using Run Scripts

On Windows:
```cmd
run_windows.bat
```

On Linux/Mac:
```bash
./run.sh
```

## Using the Spark Cleaner Directly

You can also run the Spark cleaner script directly from the command line:

```bash
spark-submit spark/cleaner.py <input_path> <output_path> [format]
```

Examples:
```bash
# Output as JSON
spark-submit spark/cleaner.py data/input.json data/output.json

# Output as CSV
spark-submit spark/cleaner.py data/input.json data/output.csv csv
```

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

## Testing the Application

1. Use the provided [sample_data.json](sample_data.json) file for testing
2. Upload the file through the web interface
3. Click "Clean Data"
4. Download the cleaned file when processing completes

## Customization

To customize the cleaning process:
1. Modify the functions in [spark/cleaner.py](spark/cleaner.py)
2. Add new transformation functions as needed
3. Update the [clean_json()](spark/cleaner.py#L110-L165) function to include new steps

## Troubleshooting

1. **Spark not found**: Ensure `spark-submit` is in your PATH
2. **Java errors**: Verify Java 8+ is installed and JAVA_HOME is set
3. **Permission errors**: Check folder permissions for uploads/ and cleaned/ directories
4. **Memory issues**: Adjust Spark configuration in cleaner.py for large files

Enjoy your JSON Data Cleaner application!