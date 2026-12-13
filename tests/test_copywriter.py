
import unittest

from pydantic import ValidationError

from src.copywriter import (
    transform_tone,
    transform_tone_async,
    transform_multiple_async
)

from src.schemas import CopywritingRequest


class TestCopywriter(unittest.TestCase):

    def test_tone_transformation(self):
        original_text = "Our millet mix is healthy and tasty."

        result = transform_tone(
            original_text,
            "playful",
            "instagram",
            "medium"
        )

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())

        print("\nOriginal:", original_text)
        print("Transformed:", result)

    def test_custom_generation_settings(self):
        result = transform_tone(
            "Our millet mix is healthy and tasty.",
            "professional",
            "linkedin",
            "short",
            temperature=0.3,
            top_p=0.8
        )

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())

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

    async def test_async_tone_transformation(self):
        result = await transform_tone_async(
            "Our millet mix is healthy and tasty.",
            "playful",
            "instagram",
            "short"
        )

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())

        print("\nAsync copywriting result:", result)

    async def test_concurrent_generation(self):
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

        for result in results:
            self.assertIsInstance(result, str)
            self.assertTrue(result.strip())

        print("\nConcurrent generation results:")

        for index, result in enumerate(results, start=1):
            print(f"\nResult {index}:", result)

    async def test_invalid_concurrency_limit(self):
        with self.assertRaises(ValueError):
            await transform_multiple_async(
                [],
                max_concurrency=0
            )


if __name__ == "__main__":
    unittest.main()
