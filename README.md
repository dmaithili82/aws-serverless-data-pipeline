📊 AWS Serverless Data Pipeline — S3 + Lambda + Glue + Athena + QuickSight

This project demonstrates an **end-to-end Serverless Data Pipeline** using AWS-native services — from **data ingestion and transformation** to **serverless querying and visualization** — completely automated without EC2 or manual servers.


🧱 Architecture Overview
S3 (Raw Data)
↓
Lambda (Python ETL)
↓
S3 (Processed Data)
↓
Glue Crawler → Athena → QuickSight Dashboard





⚙️ Workflow

1. **Raw data ingestion:**  
   Upload a CSV (e.g., `sales.csv`) into an S3 bucket.

2. **Lambda trigger:**  
   S3 event invokes a Lambda function (Python + pandas) that cleans and transforms data.

3. **Processed data storage:**  
   Lambda saves the cleaned file into a “processed” S3 bucket.

4. **Glue cataloging:**  
   AWS Glue Crawler scans processed data and creates a table in the Glue Data Catalog.

5. **Athena querying:**  
   Query processed data serverlessly using standard SQL.

6. **QuickSight visualization:**  
   Connect Athena to QuickSight to create real-time analytics dashboards.



🧰 Tech Stack

| AWS Service | Purpose |
|--------------|----------|
| **S3** | Raw + processed data storage |
| **Lambda (Python)** | Serverless ETL transformation |
| **Glue** | Schema discovery & Data Catalog |
| **Athena** | Serverless SQL queries |
| **QuickSight** | Visualization dashboard |
| **Terraform (Optional)** | Infrastructure as Code automation |



🧪 Example Data

**Input CSV (`sales.csv`):**
| Product | Quantity | Price |
|----------|-----------|-------|
| Apple | 10 | 2 |
| Orange | 5 | 3 |
| Banana | 8 | 1.5 |

**Lambda Output (`processed_sales.csv`):**
| Product | Quantity | Price | Total |
|----------|-----------|-------|--------|
| Apple | 10 | 2 | 20.0 |
| Orange | 5 | 3 | 15.0 |
| Banana | 8 | 1.5 | 12.0 |

**Athena Query Example:**
SELECT product, SUM(total) AS total_sales
FROM maddy_data_db.processed
GROUP BY product;

📸 Key Screenshots

| Step | Screenshot | Description |
|------|-------------|--------------|
| 1 | ![Lambda Trigger](Screenshots/lambda_trigger.jpg) | S3 event trigger for Lambda |
| 2 | ![Processed Data in S3](Screenshots/processed_data_s3.jpg) | Cleaned CSV in processed bucket |
| 3 | ![Athena Query Results](Screenshots/athena_query.jpg) | Query results in Athena |
| 4 | ![QuickSight Dashboard](Screenshots/quicksight_dashboard.jpg) | Visualization in QuickSight |


