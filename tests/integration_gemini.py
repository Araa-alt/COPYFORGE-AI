
import unittest

from src.config import get_api_key
from src.gemini_client import (
    generate_text,
    generate_text_async,
    close_sync_client
)


def require_api_key():
    """
    Skip integration tests when no Gemini API key is configured.
    """

    try:
        get_api_key()

    except ValueError as error:
        raise unittest.SkipTest(str(error))


class TestGeminiConnection(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        require_api_key()

    def test_generate_text(self):

        response = generate_text(
            "Reply with exactly: COPYFORGE connected!"
        )

        self.assertIsInstance(response, str)
        self.assertTrue(response.strip())

        print("\nSynchronous Gemini response:", response)


class TestAsyncGeminiConnection(unittest.IsolatedAsyncioTestCase):

    @classmethod
    def setUpClass(cls):
        require_api_key()

    async def test_generate_text_async(self):

        response = await generate_text_async(
            "Reply with exactly: COPYFORGE async connected!"
        )

        self.assertIsInstance(response, str)
        self.assertTrue(response.strip())

        print("\nAsynchronous Gemini response:", response)


def tearDownModule():
    """
    Close the shared synchronous client after testing.
    Async clients close within their own requests.
    """

    close_sync_client()


if __name__ == "__main__":
    unittest.main()
