import json
import logging
from typing import List, Dict, Type
from adapters.base_adapter import BaseAdapter
from adapters.network_adapter import NetworkTimeAdapter
from adapters.system_load_adapter import SystemCpuLoadAdapter

class TestRunner:
    """Orchestrates the loading, execution, and reporting of tests."""

    def __init__(self, test_data_path: str):
        """Initializes the TestRunner.

        Args:
            test_data_path (str): The file path to the JSON file containing
                the declarative test cases.
        """
        self.test_data_path = test_data_path
        self.logger = logging.getLogger("TestFramework")
        self._adapter_map = self._register_adapters()
        self.results = []

    def _register_adapters(self) -> Dict[str, Type[BaseAdapter]]:
        """Creates a mapping from test types to adapter classes.

        This method provides an extensible way to add new test types and
        their corresponding adapter implementations.

        Returns:
            Dict[str, Type[BaseAdapter]]: A dictionary where keys are test
            type strings and values are the adapter classes.
        """
        return {
            "network_time_check": NetworkTimeAdapter,
            "system_cpu_load_check": SystemCpuLoadAdapter,
        }

    def load_tests(self) -> List[Dict]:
        """Loads test cases from the specified JSON file.

        Returns:
            List[Dict]: A list of test case dictionaries. Returns an empty
            list if the file cannot be read or parsed.
        """
        try:
            with open(self.test_data_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            self.logger.error(f"Failed to load test cases: {e}")
            return []

    def run(self):
        """Executes all enabled test cases found in the test data file."""
        tests = self.load_tests()
        if not tests:
            self.logger.warning("No test cases to run.")
            return

        self.logger.info(f"Starting test run. Found {len(tests)} total cases.")

        for i, test_case in enumerate(tests):
            test_name = test_case.get("test_name", f"Test Case #{i+1}")
            is_enabled = test_case.get("enabled", True)

            if not is_enabled:
                self.logger.info(f"Skipping disabled test: '{test_name}'")
                result = {"name": test_name, "status": "SKIPPED", "details": ""}
                self.results.append(result)
                continue

            test_type = test_case.get("test_type")
            adapter_class = self._adapter_map.get(test_type)

            if not adapter_class:
                msg = f"No adapter found for test type '{test_type}'"
                self.logger.error(f"Test '{test_name}' FAILED: {msg}")
                result = {"name": test_name, "status": "ERROR", "details": msg}
                self.results.append(result)
                continue

            self.logger.info(f"--- Running test: '{test_name}' ---")
            try:
                adapter = adapter_class(test_case)
                passed, message = adapter.execute()
                status = "PASSED" if passed else "FAILED"
                self.logger.info(f"Result: {status} - {message}")
                result = {"name": test_name, "status": status, "details": message}
                self.results.append(result)

            except Exception as e:
                msg = f"An unexpected error occurred during test execution: {e}"
                self.logger.error(f"Test '{test_name}' ERROR: {msg}")
                result = {"name": test_name, "status": "ERROR", "details": msg}
                self.results.append(result)

    def print_summary(self):
        """Prints a summary of the test run results to the console."""
        passed_count = sum(1 for r in self.results if r["status"] == "PASSED")
        failed_count = sum(1 for r in self.results if r["status"] == "FAILED")
        error_count = sum(1 for r in self.results if r["status"] == "ERROR")
        skipped_count = sum(1 for r in self.results if r["status"] == "SKIPPED")
        total_run = len(self.results) - skipped_count

        self.logger.info("="*50)
        self.logger.info("TEST RUN SUMMARY")
        self.logger.info("="*50)
        for result in self.results:
            self.logger.info(f"[{result['status']}] {result['name']}")
        self.logger.info("-"*50)
        self.logger.info(
            f"Total: {len(self.results)} | Run: {total_run} | Passed: {passed_count} | "
            f"Failed: {failed_count} | Errors: {error_count} | Skipped: {skipped_count}"
        )
        self.logger.info("="*50)