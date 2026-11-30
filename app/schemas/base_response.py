BASE_RESPONSES=dict({
        '500': {
            "description": "Internal Server Error",
            "content": {
                "application/json": {
                    "example": {"msg": "Internal Server Error"}
                }
            },
        },
        '400': {
            "description": "Bad Request",
            "content": {
                "application/json": {
                    "example": {"msg": "Bad Request"}
                }
            },
        },
    },)


def create_response(entity_process_error=""):
    if entity_process_error:
        BASE_RESPONSES['422'] = entity_process_error
    return BASE_RESPONSES