from  rest_framework.views import exception_handler

def custom_exception_handler(exc, context):

    response = exception_handler(exc,context)

    if response is None:
        return None

    data = response.data

    if isinstance(data, dict) and "detail" in data:
        message = str(data["detail"])
        details = {k: v for k, v in data.items() if k != "detail"}
    else:
        message = "Validation failed" if response.status_code == 400 else "Request failed"
        details = data

    response.data = {"error": message, "details": details}
    return response