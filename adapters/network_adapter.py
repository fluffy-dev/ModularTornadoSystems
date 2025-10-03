import requests
from datetime import datetime
from adapters.base_adapter import BaseAdapter

class NetworkTimeAdapter(BaseAdapter):
    """Adapter for performing network-based time synchronization tests."""

    def execute(self) -> tuple[bool, str]:
        """Executes the time synchronization test.

        Fetches the current time from a specified API endpoint and compares it
        with the local machine time. The test passes if the difference is
        within a given threshold.

        Returns:
            tuple[bool, str]: A tuple containing a boolean indicating the
            test result (True for pass, False for fail) and a descriptive

            message.
        """
        url = self.test_case["params"]["url"]
        max_delta = self.test_case["params"]["max_delta_seconds"]

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            server_time_str = response.text
            # The API returns time in "dd/MM/yyyy HH:mm:ss" format
            # We need to adapt the format string to parse it correctly.
            # Example response: "03/10/2025 20:45:10"
            server_time = datetime.strptime(server_time_str, "%d/%m/%Y %H:%M:%S")
            local_time = datetime.now()

            time_difference = abs((server_time - local_time).total_seconds())

            if time_difference <= max_delta:
                return (True, f"Time difference is {time_difference:.2f}s "
                              f"(within {max_delta}s limit).")
            else:
                return (False, f"Time difference of {time_difference:.2f}s "
                               f"exceeds the {max_delta}s limit.")

        except requests.exceptions.RequestException as e:
            return (False, f"Network request failed: {e}")
        except ValueError as e:
            return (False, f"Failed to parse server time response: {e}")
        except Exception as e:
            return (False, f"An unexpected error occurred: {e}")