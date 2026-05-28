def success_response(message, status_code=200):

    return {
        "message": message
    }, status_code


def error_response(message, status_code=400):

    return {
        "error": message
    }, status_code