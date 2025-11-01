variable "aws_region" {
  description = "AWS region"
  default     = "us-east-1"
}

variable "bucket_name" {
  description = "Name for the input S3 bucket"
  default     = "termux-s3-event-bucket"
}
