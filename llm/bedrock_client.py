import boto3
import json

client = boto3.client("bedrock-runtime")

def call_bedrock(prompt):
    response = client.invoke_model(
        modelId="anthropic.claude-3",
        body=json.dumps({
            "messages": [{"role": "user", "content": prompt}]
        })
    )

    return json.loads(response["body"].read())