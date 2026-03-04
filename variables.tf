variable "project_id" {
  type        = string
  description = "vikasini-assign"
}

# variable "composer_region" {
#   type        = string
#   default     = "us-central1"
# }

# variable "composer_name" {
#   type        = string
#   default     = "demo-composer"
# }

# variable "composer_image_version" {
#   type        = string
#   default     = "composer-3-airflow-3.1.0"
# }

variable "environment_size" {
  type        = string
  default     = "ENVIRONMENT_SIZE_SMALL"
}
variable "composer_service_account" {
  type = string
}
variable "bucket_name" {
  type = string
}

variable "bucket_location" {
  type    = string
  default = "US"
}
variable "bq_dataset_id" {
  type = string
}

variable "bq_location" {
  type    = string
  default = "US"
}
variable "cloud_function_name" {
  type = string
}

variable "cloud_function_region" {
  type    = string
  default = "us-central1"
}

variable "region" {
  type    = string
  default = "us-central1"
}

variable "composer_name" {
  type = string
}

variable "service_account_id" {
  type = string
}

variable "network" {
  type = string
}

variable "subnetwork" {
  type = string
}

variable "image_version" {
  type    = string
  default = "composer-3-airflow-3.1.0"
}

variable "env_variables" {
  type    = map(string)
  default = {}
}

variable "pypi_packages" {
  type    = map(string)
  default = {}
}


variable "source_bucket" {
  type = string
}
 
variable "source_object" {
  type = string
}
variable "labels" {
  description = "Labels for the function"
  type        = map(string)
  default     = {}
}