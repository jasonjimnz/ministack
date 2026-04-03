"""
Sagemaker Emulator.
JSON-based API via X-Amz-Target.
Supports:
"""

import json
import logging
from ministack.core.responses import json_response, error_response_json, new_uuid

logger = logging.getLogger("sagemaker")

ACCOUNT_ID = "000000000000"
REGION = "us-east-1"

_state: dict = {}  # in-memory storage


async def handle_request(method, path, headers, body, query_params):
    target = headers.get("x-amz-target", "")
    action = target.split(".")[-1] if "." in target else ""

    try:
        data = json.loads(body) if body else {}
    except json.JSONDecodeError:
        return error_response_json("SerializationException", "Invalid JSON", 400)

    # TODO: Sagemaker will require additional capabilities, at least one container
    #  for waiting for signals, having Redis, Celery could be an option for handling
    #  tasks, Kafka can be an option for event-driven behaviour if it doesn't collide
    #  with MSK integration (not in this feature), maybe an internal Kafka is an option.
    #  For Notebooks just setting up a Jupyter server with pre-configured environment and
    #  exposing it via a URL could be enough, if it requires to add more isolated environments,
    #  an internal service should be done just for creating a virtualenv based on global venv
    #  and serving in a different port, then re-route the port to an subdomain or path.
    #  For Sagemaker Endpoints, it uses containers and Lambdas so, creating a container that
    #  can handle the package installation and then, getting files from S3 and deploying the model
    #  should be enough, the "Small Worker" should be enough for handling the processing jobs and endpoints,
    #  because it has the capabilities of having isolated environment and coexists in the same network.
    # TODO: Implement Sagemaker Processing Job functionality (Small Worker)
    # TODO: Implement Sagemaker Endpoints functionality (Lambda + Small Worker)
    # TODO: Implement Sagemaker Notebooks functionality (Jupyter pre-configured server)
    handlers = {
        "create_processing_job": _create_processing_job,
        "delete_processing_job": _delete_processing_job,
        "describe_processing_job": _describe_processing_job,
        "list_processing_jobs": _list_processing_jobs,
        "stop_processing_job": _stop_processing_job,
    }

    handler = handlers.get(action)
    if not handler:
        return error_response_json("InvalidAction", f"Unknown action: {action}", 400)
    return handler(data)


def _create_processing_job(data):
    """
    Official docs:
    https://docs.aws.amazon.com/boto3/latest/reference/services/sagemaker/client/create_processing_job.html
    """
    return json_response({})


def _delete_processing_job(data):
    """
    Official docs:
    https://docs.aws.amazon.com/boto3/latest/reference/services/sagemaker/client/delete_processing_job.html
    """
    return json_response({})


def _describe_processing_job(data):
    """
    Official docs:
    https://docs.aws.amazon.com/boto3/latest/reference/services/sagemaker/client/describe_processing_job.html
    """
    return json_response({})


def _list_processing_jobs(data):
    """
    Official docs:
    https://docs.aws.amazon.com/boto3/latest/reference/services/sagemaker/client/list_processing_jobs.html
    """
    return json_response({})


def _stop_processing_job(data):
    """
    Official docs:
    https://docs.aws.amazon.com/boto3/latest/reference/services/sagemaker/client/stop_processing_job.html
    """
    return json_response({})


def reset():
    _state.clear()
