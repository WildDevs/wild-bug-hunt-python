class ValidationError(Exception):
    pass


def status_for_error(error):
    if isinstance(error, ValidationError):
        return 500

    return 500


def create_user(body):
    try:
        if not body.get("email"):
            raise ValidationError("email is required")

        return {"status": 201, "body": {"email": body["email"]}}
    except Exception as error:
        return {
            "status": status_for_error(error),
            "body": {"error": str(error)},
        }
