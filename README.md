# Cloud ETL Pipeline with Anomaly Detection

## Overview

An ETL (Extract, Transform, Load) pipeline that moves raw operational data from cloud storage into a reporting table. It cleans the data, flags anomalies, and prepares a trusted table for analytics.

## Problem

Raw files arrived from many systems with duplicates, missing values, and sudden spikes. Manual cleaning was slow. Bad rows reached reports and caused wrong decisions.

## What I built

- A pipeline that ingests raw files from Amazon S3.
- Cleaning steps that remove duplicates and drop incomplete or invalid rows.
- Anomaly detection that flags unusual values before they reach reports.
- A transformed, curated table loaded into Amazon Redshift for analytics and reporting.
- A repeatable process so the data is processed the same way every time.

## Tools

AWS S3, AWS Glue, Python (pandas, numpy), SQL, Amazon Redshift

## Sample code

The real pipeline runs on AWS Glue with S3 and Redshift. This repo includes a small local Python version of the same steps, so anyone can run it. It uses **fake sample data** with 18 energy usage records. The data includes one duplicate, one negative value, one missing cost, and one large spike. It is not company data.

Files:

- `etl_pipeline.py` - the pipeline script.
- `raw_energy_usage.csv` - fake raw input data.

How to run:

```
pip install pandas
python etl_pipeline.py
```

What the script does:

1. Extracts the raw file.
2. Removes one duplicate record and drops incomplete or invalid rows.
3. Flags anomalies with a z-score check.
4. Summarizes energy use and cost by site.
5. Saves the curated table to `curated_energy_usage.csv`.

## Outcome

Analytics teams get clean, trusted data without manual cleaning. Anomalies are caught early. Reports and dashboards run on a reliable table.

Note: The real project is work done for my employer. The data and the pipeline belong to the company. The code here uses sample data. I can walk through the design in an interview.
