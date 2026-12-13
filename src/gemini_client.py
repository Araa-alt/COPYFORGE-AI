
import asyncio
import time

from google import genai
from google.genai import types, errors

from src.config import GEMINI_API_KEY


# Shared synchronous Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

_sync_client_closed = False

# Retry configuration
MAX_ATTEMPTS = 3

RETRYABLE_STATUS_CODES = {
    429,  # Too many requests
    500,  # Internal server error
    502,  # Bad gateway
    503,  # Service unavailable
    504   # Gateway timeout
}


def generate_text(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9
) -> str:
    """
    Synchronous Gemini text generation
    with automatic retry handling.
    """

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                    top_p=top_p
                )
            )

            return response.text or ""

        except errors.APIError as error:

            if (
                error.code not in RETRYABLE_STATUS_CODES
                or attempt == MAX_ATTEMPTS
            ):
                raise

            delay = 2 ** attempt

            print(
                f"Gemini API error {error.code}. "
                f"Retrying in {delay} seconds "
                f"(attempt {attempt + 1}/{MAX_ATTEMPTS})..."
            )

            time.sleep(delay)


async def generate_text_async(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9
) -> str:
    """
    Asynchronous Gemini text generation
    with automatic retry handling.
    """

    async_client_owner = genai.Client(
        api_key=GEMINI_API_KEY
    )

    try:
        async with async_client_owner.aio as async_client:

            for attempt in range(1, MAX_ATTEMPTS + 1):

                try:
                    response = await async_client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=temperature,
                            top_p=top_p
                        )
                    )

                    return response.text or ""

                except errors.APIError as error:

                    if (
                        error.code not in RETRYABLE_STATUS_CODES
                        or attempt == MAX_ATTEMPTS
                    ):
                        raise

                    delay = 2 ** attempt

                    print(
                        f"Gemini API error {error.code}. "
                        f"Retrying in {delay} seconds "
                        f"(attempt {attempt + 1}/{MAX_ATTEMPTS})..."
                    )

                    await asyncio.sleep(delay)

    finally:
        async_client_owner.close()


def close_sync_client():
    """
    Close the shared synchronous Gemini client.
    """

    global _sync_client_closed

    if not _sync_client_closed:
        client.close()
        _sync_client_closed = True
