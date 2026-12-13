
import unittest
from unittest.mock import patch, AsyncMock

from pydantic import ValidationError

from src.copywriter import (
    transform_tone,
    transform_tone_async,
    transform_multiple_async
)

from src.schemas import CopywritingRequest


class TestCopywriter(unittest.TestCase):

    @patch("src.copywriter.generate_text")
    def test_tone_transformation(self, mock_generate):

        mock_generate.return_value = "A playful rewrite of your copy!"

        result = transform_tone(
            "Our millet mix is healthy and tasty.",
            "playful",
            "instagram",
            "medium"
        )

        self.assertEqual(
            result,
            "A playful rewrite of your copy!"
        )

        mock_generate.assert_called_once()

    @patch("src.copywriter.generate_text")
    def test_custom_generation_settings(self, mock_generate):

        mock_generate.return_value = "Professional copy."

        result = transform_tone(
            "Our millet mix is healthy and tasty.",
            "professional",
            "linkedin",
            "short",
            temperature=0.3,
            top_p=0.8
        )

        self.assertEqual(result, "Professional copy.")

        mock_generate.assert_called_once()

        call_kwargs = mock_generate.call_args.kwargs

        self.assertEqual(call_kwargs["temperature"], 0.3)
        self.assertEqual(call_kwargs["top_p"], 0.8)

    def test_empty_text_is_rejected(self):

        with self.assertRaises(ValidationError):
            CopywritingRequest(
                text="",
                tone="playful",
                platform="instagram",
                length="medium"
            )

    def test_too_long_text_is_rejected(self):

        with self.assertRaises(ValidationError):
            CopywritingRequest(
                text="A" * 5001,
                tone="playful",
                platform="instagram",
                length="medium"
            )

    def test_invalid_tone_is_rejected(self):

        with self.assertRaises(ValidationError):
            CopywritingRequest(
                text="Hello world",
                tone="whatever-i-want",
                platform="instagram",
                length="medium"
            )

    def test_valid_tone_is_accepted(self):

        request = CopywritingRequest(
            text="Hello world",
            tone="playful",
            platform="instagram",
            length="medium"
        )

        self.assertEqual(request.tone, "playful")

    def test_invalid_platform_is_rejected(self):

        with self.assertRaises(ValidationError):
            CopywritingRequest(
                text="Hello world",
                tone="playful",
                platform="tiktok",
                length="medium"
            )

    def test_valid_platform_is_accepted(self):

        request = CopywritingRequest(
            text="Hello world",
            tone="playful",
            platform="linkedin",
            length="medium"
        )

        self.assertEqual(request.platform, "linkedin")


class TestAsyncCopywriter(unittest.IsolatedAsyncioTestCase):

    @patch("src.copywriter.generate_text_async", new_callable=AsyncMock)
    async def test_async_tone_transformation(self, mock_generate):

        mock_generate.return_value = "Async playful copy!"

        result = await transform_tone_async(
            "Our millet mix is healthy and tasty.",
            "playful",
            "instagram",
            "short"
        )

        self.assertEqual(result, "Async playful copy!")

        mock_generate.assert_awaited_once()

    @patch("src.copywriter.transform_tone_async", new_callable=AsyncMock)
    async def test_concurrent_generation(self, mock_transform):

        mock_transform.side_effect = [
            "Playful copy",
            "Professional copy",
            "Friendly copy"
        ]

        requests = [
            {
                "text": "Our millet mix is healthy and tasty.",
                "tone": "playful",
                "platform": "instagram",
                "length": "short"
            },
            {
                "text": "Our millet mix is healthy and tasty.",
                "tone": "professional",
                "platform": "linkedin",
                "length": "short"
            },
            {
                "text": "Our millet mix is healthy and tasty.",
                "tone": "friendly",
                "platform": "facebook",
                "length": "short"
            }
        ]

        results = await transform_multiple_async(
            requests,
            max_concurrency=2
        )

        self.assertEqual(len(results), 3)

        self.assertEqual(
            results,
            [
                "Playful copy",
                "Professional copy",
                "Friendly copy"
            ]
        )

        self.assertEqual(mock_transform.await_count, 3)

    async def test_invalid_concurrency_limit(self):

        with self.assertRaises(ValueError):
            await transform_multiple_async(
                [],
                max_concurrency=0
            )


if __name__ == "__main__":
    unittest.main()
