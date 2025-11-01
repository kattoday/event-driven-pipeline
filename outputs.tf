output "bucket_name" {
  value = aws_s3_bucket.input_bucket.bucket
}

output "lambda_name" {
  value = aws_lambda_function.s3_handler.function_name
}

output "sns_topic_arn" {
  value = aws_sns_topic.s3_notifications.arn
}
