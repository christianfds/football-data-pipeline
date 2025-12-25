# tests/README.md

## Running Tests

To run the test suite:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run tests from the `src` directory:
   ```bash
   cd src
   pytest tests/
   ```

## Test Structure

- `test_data_parser.py`: Tests HTML parsing functionality
- `test_data_transformer.py`: Tests data transformation to Match objects

Tests use snapshot-style assertions where expected outputs are defined in the test code. If behavior changes, update the expected values accordingly.

## Adding New Tests

- Place test files in `tests/` directory
- Use descriptive test names
- Mock external dependencies where possible
- For snapshot tests, define expected outputs clearly in assertions