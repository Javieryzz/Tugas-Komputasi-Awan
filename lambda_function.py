import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EquipmentLoans')

def decimal_default(obj):
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    raise TypeError

def lambda_handler(event, context):
    method = event.get('requestContext', {}).get('http', {}).get('method', 'GET')
    path_params = event.get('pathParameters') or {}
    
    try:
        # GET /loans
        if method == 'GET':
            res = table.scan()
            return response(200, res.get('Items', []))
            
        # POST /loans
        elif method == 'POST':
            body = json.loads(event.get('body', '{}'))
            table.put_item(Item=body)
            return response(201, {'message': 'Loan recorded successfully', 'data': body})
            
        # PUT /loans/{loanId}
        elif method == 'PUT':
            loan_id = path_params.get('loanId')
            body = json.loads(event.get('body', '{}'))
            table.update_item(
                Key={'loanId': loan_id},
                UpdateExpression="SET #s = :status",
                ExpressionAttributeNames={'#s': 'status'},
                ExpressionAttributeValues={':status': body.get('status', 'RETURNED')}
            )
            return response(200, {'message': f'Loan {loan_id} updated successfully'})
            
        # DELETE /loans/{loanId}
        elif method == 'DELETE':
            loan_id = path_params.get('loanId')
            table.delete_item(Key={'loanId': loan_id})
            return response(200, {'message': f'Loan {loan_id} deleted successfully'})
            
        return response(400, {'error': 'Unsupported HTTP method'})
    except Exception as e:
        return response(500, {'error': str(e)})

def response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(body, default=decimal_default)
    }