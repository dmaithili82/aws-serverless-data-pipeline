import boto3
import csv
import io
import os

s3 = boto3.client('s3')
DEST_BUCKET = os.environ.get('PROCESSED_BUCKET')

def lambda_handler(event, context):
    record = event['Records'][0]
    source_bucket = record['s3']['bucket']['name']
    source_key = record['s3']['object']['key']

    # Read CSV from S3
    obj = s3.get_object(Bucket=source_bucket, Key=source_key)
    body = obj['Body'].read().decode('utf-8').splitlines()
    reader = csv.DictReader(body)

    rows = []
    headers = reader.fieldnames or []
    if 'Total' not in headers:
        headers = headers + ['Total']

    for row in reader:
        try:
            q = float(row.get('Quantity', ''))
            p = float(row.get('Price', ''))
            row['Total'] = q * p
            rows.append(row)
        except Exception:
            continue

    # Write processed CSV back to S3 with correct content type
    out_buf = io.StringIO()
    writer = csv.DictWriter(out_buf, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)

    dest_key = f"processed_{source_key}"
    s3.put_object(
        Bucket=DEST_BUCKET,
        Key=dest_key,
        Body=out_buf.getvalue(),
        ContentType='text/csv'
    )

    print(f"✅ Processed {source_key} -> s3://{DEST_BUCKET}/{dest_key} ({len(rows)} rows)")
    return {"status": "success", "rows": len(rows), "output_key": dest_key}
