
import unittest

from src.gemini_client import (
    generate_text,
    generate_text_async,
    close_sync_client
)


class TestGeminiConnection(unittest.TestCase):

    def test_generate_text(self):
        response = generate_text(
            "Reply with exactly: COPYFORGE connected!"
        )

        self.assertIsInstance(response, str)
        self.assertTrue(response.strip())

        print("\nSynchronous Gemini response:", response)


class TestAsyncGeminiConnection(unittest.IsolatedAsyncioTestCase):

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
