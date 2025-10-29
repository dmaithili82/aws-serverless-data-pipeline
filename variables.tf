variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "raw_bucket_prefix" {
  description = "Prefix for raw data bucket"
  type        = string
  default     = "maddy-raw-data-bucket"
}

variable "processed_bucket_prefix" {
  description = "Prefix for processed data bucket"
  type        = string
  default     = "maddy-processed-data-bucket"
}

variable "lambda_function_name" {
  description = "Lambda function name"
  type        = string
  default     = "maddy-etl-lambda"
}
