
import unittest
from unittest.mock import patch

from devopsguard import check_region


class TestRegionCheck(unittest.TestCase):

    @patch("devopsguard.get_aws_region")
    def test_allowed_region(self, mock_region):
        mock_region.return_value = "ap-southeast-1"

        result = check_region("ap-southeast-1")

        self.assertEqual(result, 0)

    @patch("devopsguard.get_aws_region")
    def test_wrong_region(self, mock_region):
        mock_region.return_value = "ap-south-1"

        result = check_region("ap-southeast-1")

        self.assertEqual(result, 1)

    @patch("devopsguard.get_aws_region")
    def test_missing_region(self, mock_region):
        mock_region.return_value = None

        result = check_region("ap-southeast-1")

        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()
