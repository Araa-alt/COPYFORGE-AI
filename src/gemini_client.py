
import asyncio
import time

from google import genai
from google.genai import types, errors

from src.config import get_api_key


# Shared synchronous Gemini client
client = None
_sync_client_closed = False


def get_sync_client():
    """
    Create the synchronous Gemini client when needed.
    """

    global client, _sync_client_closed

    if client is None or _sync_client_closed:
        client = genai.Client(api_key=get_api_key())
        _sync_client_closed = False

    return client


# Retry configuration
MAX_ATTEMPTS = 3

RETRYABLE_STATUS_CODES = {
    429,
    500,
    502,
    503,
    504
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

    gemini_client = get_sync_client()

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:
            response = gemini_client.models.generate_content(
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
        api_key=get_api_key()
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

    global client, _sync_client_closed

    if client is not None and not _sync_client_closed:
        client.close()
        _sync_client_closed = True
