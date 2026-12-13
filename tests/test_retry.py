
import unittest
from unittest.mock import (
    patch,
    MagicMock,
    AsyncMock
)
from types import SimpleNamespace

from google.genai import errors

from src.gemini_client import (
    generate_text,
    generate_text_async
)


def make_api_error(status_code):
    return errors.APIError(
        status_code,
        {"message": "Simulated API failure"}
    )


class TestSyncRetry(unittest.TestCase):

    def setUp(self):
        self.mock_client = MagicMock()

    @patch("src.gemini_client.time.sleep")
    @patch("src.gemini_client.get_sync_client")
    def test_retries_then_succeeds(
        self,
        mock_get_client,
        mock_sleep
    ):

        mock_get_client.return_value = self.mock_client

        self.mock_client.models.generate_content.side_effect = [
            make_api_error(503),
            SimpleNamespace(text="Success after retry")
        ]

        result = generate_text("Test prompt")

        self.assertEqual(
            result,
            "Success after retry"
        )

        self.assertEqual(
            self.mock_client.models.generate_content.call_count,
            2
        )

        mock_sleep.assert_called_once_with(2)

    @patch("src.gemini_client.time.sleep")
    @patch("src.gemini_client.get_sync_client")
    def test_non_retryable_error(
        self,
        mock_get_client,
        mock_sleep
    ):

        mock_get_client.return_value = self.mock_client

        self.mock_client.models.generate_content.side_effect = (
            make_api_error(400)
        )

        with self.assertRaises(errors.APIError):
            generate_text("Test prompt")

        self.assertEqual(
            self.mock_client.models.generate_content.call_count,
            1
        )

        mock_sleep.assert_not_called()

    @patch("src.gemini_client.time.sleep")
    @patch("src.gemini_client.get_sync_client")
    def test_failure_after_all_retries(
        self,
        mock_get_client,
        mock_sleep
    ):

        mock_get_client.return_value = self.mock_client

        self.mock_client.models.generate_content.side_effect = (
            make_api_error(503)
        )

        with self.assertRaises(errors.APIError):
            generate_text("Test prompt")

        self.assertEqual(
            self.mock_client.models.generate_content.call_count,
            3
        )

        self.assertEqual(
            [call.args[0] for call in mock_sleep.call_args_list],
            [2, 4]
        )


class TestAsyncRetry(unittest.IsolatedAsyncioTestCase):

    @patch("src.gemini_client.get_api_key", return_value="fake-test-key")
    @patch("src.gemini_client.asyncio.sleep", new_callable=AsyncMock)
    @patch("src.gemini_client.genai.Client")
    async def test_async_retries_then_succeeds(
        self,
        mock_client_class,
        mock_sleep,
        mock_get_api_key
    ):

        mock_owner = MagicMock()
        mock_async_client = MagicMock()

        mock_owner.aio.__aenter__ = AsyncMock(
            return_value=mock_async_client
        )

        mock_owner.aio.__aexit__ = AsyncMock(
            return_value=False
        )

        mock_client_class.return_value = mock_owner

        mock_async_client.models.generate_content = AsyncMock(
            side_effect=[
                make_api_error(503),
                SimpleNamespace(text="Async success after retry")
            ]
        )

        result = await generate_text_async("Test prompt")

        self.assertEqual(
            result,
            "Async success after retry"
        )

        self.assertEqual(
            mock_async_client.models.generate_content.call_count,
            2
        )

        mock_sleep.assert_awaited_once_with(2)

        mock_owner.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
