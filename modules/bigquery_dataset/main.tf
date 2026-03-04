resource "google_bigquery_dataset" "dataset" {
  project    = var.project_id
  dataset_id = var.dataset_id
  location   = var.location

  delete_contents_on_destroy = var.delete_contents_on_destroy

  labels = var.labels
}