# Automated Financial Data Pipeline

## Overview
This project implements an automated data engineering pipeline for ingesting and processing financial market data. The pipeline pulls market data from external APIs, performs cleaning and transformations using PySpark, and prepares analytics-ready datasets for downstream consumption in Snowflake.

The goal of this project is to demonstrate practical data engineering workflows commonly used in financial services and investment banking environments, with a focus on scalability, data quality, and automation.

---

## Key Capabilities

- Ingests financial market data from REST APIs (Yahoo Finance)
- Handles semi-structured JSON data and normalizes it for analytics
- Applies data cleaning and aggregations using PySpark
- Prepares curated datasets for loading into Snowflake
- Stores raw and processed data in cloud storage
- Automates daily execution using Jenkins
- Follows secure credential management practices

---

## Pipeline Flow

1. Market data is fetched from external APIs in JSON format  
2. Raw data is stored for traceability and reprocessing  
3. PySpark is used to clean, validate, and transform the data  
4. Curated datasets are generated for analytical use cases  
5. Final datasets are designed for loading into Snowflake  

---

## Technology Stack

- **Language & Libraries:** Python, Pandas, NumPy  
- **Distributed Processing:** PySpark  
- **Data Warehouse:** Snowflake  
- **Data Formats & APIs:** REST APIs, JSON  
- **Cloud Storage:** Azure Data Lake Gen2  
- **Automation:** Jenkins  
- **Security:** Azure Key Vault, RBAC  

---

## Snowflake Integration
The pipeline is designed to load transformed datasets into Snowflake using the Snowflake Python connector. Snowflake acts as the analytics layer, enabling efficient SQL-based querying and reporting on financial market data.

Credentials are not hardcoded and are expected to be managed using environment variables or a secrets manager in a production setup.

---

## Setup Notes

### Prerequisites
- Python 3.8 or higher  
- Access to a Snowflake account  
- Azure Data Lake Gen2 (for storage)  
- Jenkins for pipeline scheduling  

### High-Level Execution Steps
1. Clone the repository  
2. Install required Python dependencies  
3. Configure API and Snowflake credentials  
4. Set up cloud storage paths  
5. Trigger the pipeline manually or via Jenkins  

---

## Future Improvements

- Incremental data loading into Snowflake  
- Data quality checks and monitoring  
- Additional financial metrics and reporting views  


