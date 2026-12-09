import boto3

def getMembers():
    dynamodb = boto3.resource('dynamodb', region_name='eu-west-1')
    ddb_table = dynamodb.Table('member_members')
    data = ddb_table.scan()
    items = data['Items']
    while'LastEvaluatedKey' in data:
        data = ddb_table.scan(ExclusiveStartKey = data['LastEvaluatedKey'])
        items.extend(data['Items'])
    return items

