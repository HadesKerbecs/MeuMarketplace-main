import json
import os
import boto3

# Pega a URL da fila a partir das variáveis de ambiente
queue_url = os.environ.get('SQS_QUEUE_URL', 'http://localhost:4566/000000000000/minha-fila')
sqs_client = boto3.client('sqs', endpoint_url=os.environ.get('LOCALSTACK_SQS_URL', 'http://localhost:4566'), region_name='us-east-1')

def lambda_handler(event, context):
    try:
        # Simula a compra
        message_body = {
            'product_name': 'PS5',
            'purchase_status': 'Compra Efetuada'
        }

        # Envia a mensagem para a fila SQS
        sqs_client.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(message_body)
        )

        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Compra simulada com sucesso!'})
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'message': f'Erro: {str(e)}'})
        }
