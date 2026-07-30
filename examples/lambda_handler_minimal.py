"""
API Gateway Lambda proxy integration expects a specific response dict.

https://docs.aws.amazon.com/apigateway/latest/developerguide/set-up-lambda-proxy-integrations.html
"""

import json


def handler(event, context):
    # event["body"] is a string for REST API proxy; may be base64-encoded for binary.
    try:
        body = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return _response(400, {"error": "invalid JSON"})

    name = body.get("name", "world")
    return _response(200, {"message": f"Hello, {name}!"})


def _response(status_code: int, payload: dict):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload),
    }
