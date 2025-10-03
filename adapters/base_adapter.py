from abc import ABC, abstractmethod

class BaseAdapter(ABC):
    """Abstract base class for all test adapters.

    This class defines the interface that all concrete test adapters must
    implement. It ensures that the test runner can interact with any adapter
    in a uniform way.

    Attributes:
        test_case (dict): The dictionary containing the specific test case
            data, including its name, type, and parameters.
    """

    def __init__(self, test_case: dict):
        """Initializes the adapter with test case data.

        Args:
            test_case (dict): A dictionary representing a single test case
                loaded from the declarative test data source.
        """
        self.test_case = test_case

    @abstractmethod
    def execute(self) -> tuple[bool, str]:
        """Executes the test case logic.

        This method must be implemented by all subclasses. It contains the
        core logic for performing the test and determining its outcome.

        Returns:
            tuple[bool, str]: A tuple containing the test result (True for pass,
            False for fail) and a message detailing the outcome.
        """
        pass

    @property
    def name(self) -> str:
        """Returns the name of the test case.

        Returns:
            str: The descriptive name of the test.
        """
        return self.test_case.get("test_name", "Unnamed Test")