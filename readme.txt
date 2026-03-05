This project is all about learning how to build and automate Google Cloud Platform (GCP) resources using Terraform and a bit of Python.
Instead of putting everything in one giant Terraform file, I created separate modules for each service. This made the setup cleaner, reusable, and closer to how real DevOps teams manage infrastructure.
The services I worked on:

Google Cloud Storage (GCS) Bucket
BigQuery Dataset
Cloud Functions (infrastructure only)
GKE Cluster
Cloud Composer Environment
A Python script to automate service account creation and assigning iam role

The main goal was to understand how cloud services work, how Terraform modules keep things organized, and how Python can help automate repetitive tasks.

1️. GCS Bucket
A GCS bucket is like a big cloud folder where you store files—logs, backups, code, data, etc.
Bucket names must be unique across the entire world, and enabling versioning helps you recover older versions of files.

Buckets are used everywhere:
Cloud Functions store code here
BigQuery loads data from here
CI/CD uploads artifacts here

Basically, many GCP workflows start with a bucket.

2️.  BigQuery Dataset
A dataset is like a container for BigQuery tables. BigQuery is a serverless data warehouse used for analytics and large SQL workloads.

Datasets help organize:
analytical data
ETL outputs
reporting tables

3️. Cloud Function 
Cloud Functions Gen2 run event‑based or lightweight compute. Gen2 works on top of Cloud Run—faster and more scalable.
My module provisions:
the Cloud Function resource
Cloud Run‑compatible settings
service account
bucket to store the ZIP file

Functions are great for:
triggers from a bucket
automated tasks
small APIs
event processing

4️. GKE Cluster
GKE is managed Kubernetes.
It needs:
a VPC
subnets
secondary IP ranges
node pools

I understood how clusters are created, how nodes scale, and how Workload Identity connects Kubernetes service accounts with GCP IAM.
Why It Matters
Modern microservices often run on Kubernetes, so learning GKE is valuable for DevOps and cloud infrastructure roles.

5️. Cloud Composer Environment
Composer = Google’s managed Apache Airflow.

Used for workflows like:
data pipelines
ETL orchestration
scheduling tasks
multi‑step automation

6️. Python Automation Script
For this part of the project, I wrote a small Python script that automatically:

Creates a Service Account in GCP
Assigns a specific IAM role to that Service Account

Normally, these steps are done manually through the Google Cloud Console or by typing several gcloud commands, but automating them using Python makes the process faster, repeatable, and less error‑prone.

Summary on what I learned doing this project:
How different GCP services connect (networking, IAM, storage, compute).
Why Terraform modules make infrastructure clean and reusable.
How to organize Terraform code into modules and environments.
How networking concepts (like subnets & IP ranges) matter for GKE and Composer.
The importance of service accounts and IAM roles in every GCP service.
How Python can automate tasks outside Terraform.
Real‑world debugging skills for cloud errors.
How DevOps teams structure cloud automation projects.


