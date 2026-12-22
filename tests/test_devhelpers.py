import io
import json
import logging
import unittest

from devhelpers import JsonFormatter, StructuredError, get_logger


class StructuredErrorTests(unittest.TestCase):
    def test_error_has_stable_fields_and_context(self):
        error = StructuredError(
            "USER_NOT_FOUND",
            "User was not found",
            context={"user_id": 42},
        )

        self.assertEqual(str(error), "User was not found")
        self.assertEqual(
            error.to_dict(),
            {
                "type": "StructuredError",
                "code": "USER_NOT_FOUND",
                "message": "User was not found",
                "context": {"user_id": 42},
            },
        )

    def test_error_requires_code_and_message(self):
        for code, message in (("", "message"), ("code", "  ")):
            with self.subTest(code=code, message=message):
                with self.assertRaises(ValueError):
                    StructuredError(code, message)


class JsonLoggingTests(unittest.TestCase):
    def test_logger_emits_json_with_event_context_and_exception(self):
        stream = io.StringIO()
        logger = get_logger("devhelpers.test.json", stream=stream)
        try:
            try:
                raise ValueError("invalid input")
            except ValueError:
                logger.exception(
                    "Request failed",
                    extra={"event": "request.failed", "context": {"request_id": "r-1"}},
                )

            record = json.loads(stream.getvalue())
            self.assertEqual(record["level"], "ERROR")
            self.assertEqual(record["message"], "Request failed")
            self.assertEqual(record["event"], "request.failed")
            self.assertEqual(record["context"], {"request_id": "r-1"})
            self.assertIn("ValueError: invalid input", record["exception"])
            self.assertTrue(record["timestamp"].endswith("Z"))
        finally:
            for handler in logger.handlers[:]:
                logger.removeHandler(handler)
                handler.close()

    def test_repeated_logger_creation_does_not_duplicate_handlers(self):
        name = "devhelpers.test.single-handler"
        logger = get_logger(name, stream=io.StringIO())
        count = len(logger.handlers)
        try:
            self.assertIs(get_logger(name), logger)
            self.assertEqual(len(logger.handlers), count)
        finally:
            for handler in logger.handlers[:]:
                logger.removeHandler(handler)
                handler.close()

    def test_context_must_be_a_dictionary(self):
        record = logging.makeLogRecord(
            {"name": "devhelpers.test", "msg": "message", "context": ["not", "a", "mapping"]}
        )
        with self.assertRaises(TypeError):
            JsonFormatter().format(record)


if __name__ == "__main__":
    unittest.main()
