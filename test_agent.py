import unittest
from unittest.mock import patch
from agent import get_yc_startup_info, agent

class TestYCAgent(unittest.TestCase):
    @patch('smolagents.CodeAgent.run')
    def test_get_yc_startup_info(self, mock_run):
        # Setup the mock to return a pre-defined string
        mock_run.return_value = "URL: https://www.airbnb.com\\nDescription: Vacation rentals\\nVertical: Travel"

        result = get_yc_startup_info("Airbnb")

        # Verify agent.run was called with a prompt containing the startup name
        mock_run.assert_called_once()
        self.assertIn("Airbnb", mock_run.call_args[0][0])

        # Verify the returned string is correct
        self.assertIn("URL: https://www.airbnb.com", result)
        self.assertIn("Vertical: Travel", result)

if __name__ == '__main__':
    unittest.main()
