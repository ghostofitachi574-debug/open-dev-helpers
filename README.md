# Open Dev Helpers

Small, dependency-free Python helpers for building maintainable applications.
The first release provides JSON structured logging and serializable application
errors.

## Install

From a checkout:

```bash
python -m pip install .
```

Requires Python 3.10 or later and has no runtime dependencies.

## Structured logging

```python
from devhelpers import get_logger

logger = get_logger("my_service")
logger.info(
    "User signed in",
    extra={
        "event": "user.signed_in",
        "context": {"user_id": 123},
    },
)
```

Each log record is emitted as a JSON line with a UTC timestamp, level, logger
name, and message. `event` and dictionary-valued `context` fields are included
when supplied. Use `logger.exception(...)` inside an exception handler to add a
formatted traceback.

## Structured errors

```python
from devhelpers import StructuredError

error = StructuredError(
    "USER_NOT_FOUND",
    "User was not found",
    context={"user_id": 123},
)
print(error.to_dict())
```

`to_dict()` returns the stable error type, code, message, and context. Keep
secrets and other sensitive values out of context before logging or serializing.

## Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Contributions are welcome: open an issue to discuss a change, then submit a
focused pull request with tests and documentation.
