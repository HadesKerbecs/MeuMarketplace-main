import json
import os
import boto3

queue_url = os.environ.get('SQS_QUEUE_URL', 'http://localhost:4566/000000000000/minha-fila')
sqs_client = boto3.client('sqs', endpoint_url="http://localhost:4566", region_name='us-east-1')

def lambda_handler(event, context):
    try:
        # Recebe a mensagem da fila
        response = sqs_client.receive_message(
            QueueUrl=queue_url,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=1
        )

        if 'Messages' in response:
            message = response['Messages'][0]
            receipt_handle = message['ReceiptHandle']
            body = json.loads(message['Body'])

            # Deleta a mensagem após ler
            sqs_client.delete_message(QueueUrl=queue_url, ReceiptHandle=receipt_handle)

            return {
                'statusCode': 200,
                'body': json.dumps(body)
            }

        return {'statusCode': 204, 'body': json.dumps({'message': 'Sem novas mensagens'})}

    except Exception as e:
        return {'statusCode': 500, 'body': json.dumps({'message': f'Erro: {str(e)}'})}
import json
import os
import boto3

queue_url = os.environ.get('SQS_QUEUE_URL', 'http://localhost:4566/000000000000/minha-fila')
sqs_client = boto3.client('sqs', endpoint_url="http://localhost:4566", region_name='us-east-1')

def lambda_handler(event, context):
    try:
        # Recebe a mensagem da fila
        response = sqs_client.receive_message(
            QueueUrl=queue_url,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=1
        )

        if 'Messages' in response:
            message = response['Messages'][0]
            receipt_handle = message['ReceiptHandle']
            body = json.loads(message['Body'])

            # Deleta a mensagem após ler
            sqs_client.delete_message(QueueUrl=queue_url, ReceiptHandle=receipt_handle)

            return {
                'statusCode': 200,
                'body': json.dumps(body)
            }

        return {'statusCode': 204, 'body': json.dumps({'message': 'Sem novas mensagens'})}

    except Exception as e:
        return {'statusCode': 500, 'body': json.dumps({'message': f'Erro: {str(e)}'})}
