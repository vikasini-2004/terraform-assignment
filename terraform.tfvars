project_id = "vikasini-assign"

composer_service_account = "composer-sa@vikasini-assign.iam.gserviceaccount.com"
bucket_name = "vikasini-demo-bucket-12345"
bucket_location = "US"
bq_dataset_id = "vikasini_dataset"
bq_location   = "US"
cloud_function_name = "vikasini-function"
cloud_function_region = "us-central1"
region            = "us-central1"
composer_name     = "composer-demo"
service_account_id = "composer-demo-sa"

network    = "default"
subnetwork = "default"

image_version = "composer-3-airflow-3.1.0"

env_variables = {
  ENV = "dev"
}

pypi_packages = {
  pandas  = ""
  requests = ""
}
source_bucket  = "vikasini-python-file"
source_object  = "source.zip"
labels = {
  managed_by = "terraform"
  env        = "dev"
}