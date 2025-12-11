# JSON Data Cleaner API Documentation

## Overview
This document describes the RESTful API endpoints for the JSON Data Cleaner web application. The API allows users to upload JSON files, process them with Apache Spark, and download cleaned data.

## Base URL
```
http://localhost:5000
```

## Endpoints

### 1. Serve Web Interface
**Endpoint:** `GET /`  
**Description:** Serves the main web application interface  
**Response:** HTML page  

---

### 2. Upload JSON File
**Endpoint:** `POST /upload`  
**Description:** Uploads a JSON file for processing  
**Content-Type:** `multipart/form-data`  

#### Request Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| file | File | Yes | The JSON file to upload |

#### Success Response (200)
```json
{
  "message": "File uploaded successfully",
  "file_id": "uuid-string",
  "filename": "original_filename.json"
}
```

#### Error Responses
- `400 Bad Request`: Missing file or invalid file type
- `500 Internal Server Error`: Upload failed

---

### 3. Process File with Spark
**Endpoint:** `POST /process/<file_id>`  
**Description:** Processes the uploaded file using Apache Spark data cleaning pipeline  

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| file_id | String | Yes | Unique identifier of the uploaded file |

#### Query Parameters (Optional)
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| format | String | "json" | Output format ("json" or "csv") |

#### Success Response (200)
```json
{
  "message": "File processed successfully",
  "file_id": "uuid-string",
  "filename": "output_filename.json",
  "format": "json"
}
```

#### Error Responses
- `400 Bad Request`: Missing file ID
- `404 Not Found`: File not found
- `500 Internal Server Error`: Processing failed

---

### 4. Download Cleaned File
**Endpoint:** `GET /download/<file_id>`  
**Description:** Downloads the cleaned file  

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| file_id | String | Yes | Unique identifier of the processed file |

#### Success Response (200)
- File content with appropriate Content-Type header
- Content-Disposition header for download

#### Error Responses
- `400 Bad Request`: Missing file ID
- `404 Not Found`: Cleaned file not found
- `500 Internal Server Error`: Download failed

## Error Handling
All error responses follow this format:
```json
{
  "error": "Error message description"
}
```

## File Storage
- Uploaded files are stored in the `uploads/` directory
- Cleaned files are stored in the `cleaned/` directory
- Files are identified by UUID to prevent naming conflicts

## Data Cleaning Process
The Spark processing pipeline performs the following operations:

1. **Load JSON**: Reads JSON data into a Spark DataFrame
2. **Flatten Structures**: Converts nested JSON objects into flat columns
3. **Remove Null Columns**: Eliminates columns containing only null values
4. **Standardize Names**: Converts column names to snake_case format
5. **Remove Duplicates**: Eliminates duplicate rows from the dataset
6. **Output Format**: Saves cleaned data as JSON or CSV

## Example Usage Flow

1. **Upload a file**:
   ```bash
   curl -X POST -F "file=@sample.json" http://localhost:5000/upload
   ```

2. **Process the file**:
   ```bash
   curl -X POST http://localhost:5000/process/uuid-file-id
   ```

3. **Download the cleaned file**:
   ```bash
   curl -O -J http://localhost:5000/download/uuid-file-id
   ```

## Rate Limiting & Constraints
- Maximum file size: 50MB
- Only JSON files are accepted
- Each file processing operation is independent