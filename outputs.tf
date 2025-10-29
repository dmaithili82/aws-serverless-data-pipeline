output "raw_bucket_name" {
  value = aws_s3_bucket.raw.bucket
}

output "processed_bucket_name" {
  value = aws_s3_bucket.processed.bucket
}

output "lambda_function_name" {
  value = aws_lambda_function.etl.function_name
}

output "glue_database" {
  value = aws_glue_catalog_database.maddy_db.name
}

output "glue_crawler" {
  value = aws_glue_crawler.maddy_crawler.name
}

output "athena_workgroup" {
  value = aws_athena_workgroup.maddy_wg.name
}
