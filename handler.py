import runpod


def handler(job):
    """
    Example Request:

    {
        "input": {
            "prompt": "beautiful portrait"
        }
    }
    """

    job_input = job.get("input", {})

    prompt = job_input.get("prompt", "")

    return {
        "success": True,
        "message": "RunPod worker is running",
        "prompt": prompt
    }


runpod.serverless.start(
    {
        "handler": handler
    }
)