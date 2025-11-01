import boto3
import json
import os

sns = boto3.client('sns')
topic_arn = os.environ.get('TOPIC_ARN')

def lambda_handler(event, context):
    # Extract file details from S3 event
    record = event['Records'][0]
    bucket = record['s3']['bucket']['name']
    key = record['s3']['object']['key']

    message = f"New file uploaded to {bucket}: {key}"
    print(message)

    # Publish to SNS
    sns.publish(
        TopicArn=topic_arn,
        Subject='S3 File Upload Event',
        Message=message
    )

    return {
        'statusCode': 200,
        'body': json.dumps({'message': 'Notification sent'})
    }
