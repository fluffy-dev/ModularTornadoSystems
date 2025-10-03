import psutil
import time
from adapters.base_adapter import BaseAdapter


class SystemCpuLoadAdapter(BaseAdapter):
    """Adapter for monitoring system CPU load."""

    def execute(self) -> tuple[bool, str]:
        """Executes the CPU load monitoring test.

        Monitors the average CPU utilization over a specified duration to
        ensure it does not exceed a given threshold.

        Returns:
            tuple[bool, str]: A tuple containing a boolean indicating the
            test result (True for pass, False for fail) and a descriptive
            message.
        """
        max_load = self.test_case["params"]["max_load_percent"]
        duration = self.test_case["params"]["duration_seconds"]
        readings = []

        try:
            start_time = time.time()
            while time.time() - start_time < duration:
                # interval=0 means it's a non-blocking call
                cpu_percent = psutil.cpu_percent(interval=1)
                readings.append(cpu_percent)

            if not readings:
                return (False, "Could not collect any CPU readings.")

            avg_load = sum(readings) / len(readings)

            if avg_load <= max_load:
                return (True, f"Average CPU load was {avg_load:.2f}% "
                              f"(within {max_load}% limit).")
            else:
                return (False, f"Average CPU load of {avg_load:.2f}% "
                               f"exceeded the {max_load}% limit.")

        except Exception as e:
            return (False, f"An unexpected error occurred: {e}")