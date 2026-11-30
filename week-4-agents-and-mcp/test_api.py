import unittest

from rate_limit import _requests, check_rate_limit


class RateLimitTests(unittest.TestCase):
    def test_allows_up_to_limit(self):
        _requests.clear()
        for n in range(10):
            self.assertTrue(check_rate_limit("test", now=float(n)))
        self.assertFalse(check_rate_limit("test", now=10.0))

    def test_window_expires(self):
        _requests.clear()
        self.assertTrue(check_rate_limit("test", now=0.0))
        self.assertTrue(check_rate_limit("test", now=60.0))


if __name__ == "__main__":
    unittest.main()

