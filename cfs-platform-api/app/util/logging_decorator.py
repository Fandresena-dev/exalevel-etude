# app/utils/logging_decorator.py
import functools
from logic.logs.service import Service

def log_action(action: str, detail_template: str):
    """
    Decorator to log an action after the method succeeds.

    :param action: The action name (e.g. 'USER_CREATION')
    :param detail_template: A template string that can use `result` (method return value)
                            and `args`/`kwargs` from the method call.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            # Run the original function
            result = func(self, *args, **kwargs)

            # Prepare log details
            try:
                detail = detail_template.format(
                    result=result,
                    args=args,
                    kwargs=kwargs
                )
                log_data = {
                    "action": action,
                    "detail": detail,
                    "level": "INFO",
                    "user_id": getattr(result, "id", None),
                    "user_name": getattr(result, "lastname", None),
                }
                Service.feed_log(
                    action=action,
                    log_data=log_data,
                    db_session=self.db_session
                )
            except Exception as e:
                # Don’t break main logic if logging fails
                print(f"Logging failed: {e}")

            return result
        return wrapper
    return decorator
