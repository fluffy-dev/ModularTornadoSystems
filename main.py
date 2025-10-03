from core.test_runner import TestRunner
from core.logger_config import setup_logger

def main():
    """The main entry point of the test framework application.

    Initializes the logger, creates a TestRunner instance, executes the
    tests, and prints a summary of the results.
    """
    setup_logger()
    runner = TestRunner(test_data_path="tests/test_cases.json")
    runner.run()
    runner.print_summary()

if __name__ == "__main__":
    main()