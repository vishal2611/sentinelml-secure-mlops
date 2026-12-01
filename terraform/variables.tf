
variable "aws_region" {
  description = "AWS region for SentinelML"
  type        = string
  default     = "us-east-1"
}

variable "github_owner" {
  description = "GitHub repository owner"
  type        = string
  default     = "vishal2611"
}

variable "github_repo" {
  description = "SentinelML GitHub repository name"
  type        = string
  default     = "sentinelml-secure-mlops"
}

variable "dvc_bucket_name" {
  description = "S3 bucket storing the DVC dataset"
  type        = string
  default     = "sentinelml-creditcard-data-vishal-2026"
}

