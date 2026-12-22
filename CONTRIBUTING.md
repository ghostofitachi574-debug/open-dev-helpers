# Contributing

Thanks for helping improve Open Dev Helpers.

1. Open an issue to discuss larger changes before implementing them.
2. Keep pull requests focused and include tests for behavior changes.
3. Run the test suite before submitting:

   ```bash
   PYTHONPATH=src python -m unittest discover -s tests -v
   ```

4. Update the README when changing public APIs or usage.

Please keep runtime dependencies at zero unless a proposed dependency has a
clear benefit that cannot be met by the Python standard library.
