Of course. Here is a comprehensive README file in English for the project, formatted in Markdown.

---

# Python QA Test Framework

A simple, extensible, and modular framework for running automated tests. This project is designed to showcase best practices in software architecture, including the SOLID principles, clean code, and a plugin-based (adapter) design pattern.

## Overview

The primary goal of this framework is to provide a core engine for running tests that are defined declaratively and separately from the execution code. It allows for easy expansion by adding new "adapters" to handle different types of tests without modifying the core runner.

The framework comes with two pre-built adapters:
1.  **Network Time Checker**: Verifies time synchronization by comparing the local machine's time against a remote time API.
2.  **System CPU Load Checker**: Monitors the average CPU load over a specified duration to ensure it stays below a certain threshold.

## Core Features

-   **Declarative Tests**: Test cases are defined in a simple `JSON` file, separating test data from test logic.
-   **Extensible Architecture**: Easily add new types of tests by creating custom adapter classes.
-   **Resilient Execution**: The failure of one test does not stop the entire test run.
-   **Clean & Modular Design**: Adheres to SOLID, KISS, and DRY principles for maintainable and readable code.
-   **Detailed Logging**: Outputs results to both the console and a log file for easy debugging and record-keeping.
-   **No External Dependencies (beyond standard libraries and specified packages)**: Uses Python's built-in `venv` for environment management.

## Project Structure

```
qa_framework/
├── adapters/
│   ├── __init__.py                 # Makes 'adapters' a Python package
│   ├── base_adapter.py             # Abstract base class for all adapters
│   ├── network_adapter.py          # Adapter for network time tests
│   └── system_load_adapter.py      # Adapter for CPU load tests
├── core/
│   ├── __init__.py                 # Makes 'core' a Python package
│   ├── test_runner.py              # The main engine that loads and runs tests
│   └── logger_config.py            # Configuration for logging
├── results/
│   └── test_log.log                # Log file generated after a test run
├── tests/
│   └── test_cases.json             # Declarative test definitions
├── main.py                         # The main entry point of the application
└── requirements.txt                # Project dependencies
```

## Setup and Installation

### Prerequisites

-   Python 3.12 or newer.

### Instructions

1.  **Clone the Repository / Set up the Project Folder**:
    Place the project files in a directory of your choice.

2.  **Create and Activate a Virtual Environment**:
    Open a terminal in the project's root directory and run the following commands:

    ```bash
    # Create the virtual environment
    python -m venv venv

    # Activate on Windows
    .\venv\Scripts\activate

    # Activate on macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    With the virtual environment activated, install the required packages from `requirements.txt`.

    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run all the tests defined in `tests/test_cases.json`, simply execute the `main.py` script from the root of the project directory:

```bash
python main.py
```

### Output

The framework will output the status of each test to the console in real-time. A detailed log file, `test_log.log`, will also be created inside the `results/` directory.

At the end of the run, a summary is printed to the console:

```
2025-10-04 02:00:00 - INFO - ==================================================
2025-10-04 02:00:00 - INFO - TEST RUN SUMMARY
2025-10-04 02:00:00 - INFO - ==================================================
2025-10-04 02:00:00 - INFO - [PASSED] Positive: Time synchronization check
2025-10-04 02:00:00 - INFO - [FAILED] Negative: Time synchronization check with small delta
2025-10-04 02:00:00 - INFO - [PASSED] Positive: CPU load check
2025-10-04 02:00:00 - INFO - [FAILED] Negative: CPU load check with unrealistically low threshold
2025-10-04 02:00:00 - INFO - [SKIPPED] Disabled Test Example
2025-10-04 02:00:00 - INFO - --------------------------------------------------
2025-10-04 02:00:00 - INFO - Total: 5 | Run: 4 | Passed: 2 | Failed: 2 | Errors: 0 | Skipped: 1
2025-10-04 02:00:00 - INFO - ==================================================
```

## How to Add New Tests

The framework is designed for easy extension.

### 1. Adding a New Test Case

To add a new test using an *existing* adapter, simply add a new JSON object to the `tests/test_cases.json` file.

**Example**: Adding another CPU load test.

```json
{
  "test_name": "Stress Test: CPU load check under high threshold",
  "test_type": "system_cpu_load_check",
  "enabled": true,
  "params": {
    "max_load_percent": 90,
    "duration_seconds": 10
  }
}
```

### 2. Creating a New Adapter (New Test Type)

To handle a completely new type of test (e.g., checking disk space), follow these steps:

1.  **Create a new adapter file** in the `adapters/` directory (e.g., `disk_space_adapter.py`).

2.  **Define the adapter class**, making sure it inherits from `BaseAdapter` and implements the `execute` method.

    ```python
    # in adapters/disk_space_adapter.py
    import shutil
    from adapters.base_adapter import BaseAdapter

    class DiskSpaceAdapter(BaseAdapter):
        def execute(self) -> tuple[bool, str]:
            # Your logic here
            path = self.test_case["params"]["path"]
            min_free_gb = self.test_case["params"]["min_free_gb"]

            total, used, free = shutil.disk_usage(path)
            free_gb = free / (1024**3)

            if free_gb >= min_free_gb:
                return (True, f"Disk space OK: {free_gb:.2f} GB free.")
            else:
                return (False, f"Disk space LOW: {free_gb:.2f} GB free.")
    ```

3.  **Register the new adapter** in `core/test_runner.py` by adding it to the `_adapter_map` dictionary.

    ```python
    # in core/test_runner.py
    from adapters.disk_space_adapter import DiskSpaceAdapter # <-- Import it

    class TestRunner:
        # ...
        def _register_adapters(self) -> Dict[str, Type[BaseAdapter]]:
            return {
                "network_time_check": NetworkTimeAdapter,
                "system_cpu_load_check": SystemCpuLoadAdapter,
                "disk_space_check": DiskSpaceAdapter, # <-- Add the new entry
            }
        # ...
    ```

4.  **Add a test case** to `tests/test_cases.json` using the new `test_type`.

    ```json
    {
      "test_name": "Check root disk space",
      "test_type": "disk_space_check",
      "enabled": true,
      "params": {
        "path": "/",
        "min_free_gb": 20
      }
    }
    ```