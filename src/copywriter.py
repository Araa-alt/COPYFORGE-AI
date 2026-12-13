
import asyncio

from src.gemini_client import generate_text, generate_text_async
from src.schemas import CopywritingRequest
from src.platform_rules import PLATFORM_RULES


def build_prompt(request: CopywritingRequest) -> str:
    """
    Build a platform-specific copywriting prompt.
    """

    platform_instruction = PLATFORM_RULES[request.platform]

    return f"""
    You are an expert copywriter.

    Rewrite the following text in a {request.tone} tone.

    Target platform: {request.platform}

    Platform-specific instructions:
    {platform_instruction}

    Desired output length: {request.length}

    Length guidelines:
    - Short: 1–2 sentences.
    - Medium: 3–5 sentences.
    - Long: 6–10 sentences.

    Preserve the original meaning.
    Do not invent facts or add unrelated information.
    Return only the rewritten text.

    Original text:
    {request.text}
    """


def transform_tone(
    text: str,
    tone: str,
    platform: str,
    length: str,
    temperature: float = 0.7,
    top_p: float = 0.9
) -> str:
    """
    Synchronous copywriting function.
    """

    request = CopywritingRequest(
        text=text,
        tone=tone,
        platform=platform,
        length=length
    )

    prompt = build_prompt(request)

    return generate_text(
        prompt,
        temperature=temperature,
        top_p=top_p
    )


async def transform_tone_async(
    text: str,
    tone: str,
    platform: str,
    length: str,
    temperature: float = 0.7,
    top_p: float = 0.9
) -> str:
    """
    Asynchronous copywriting function.
    """

    request = CopywritingRequest(
        text=text,
        tone=tone,
        platform=platform,
        length=length
    )

    prompt = build_prompt(request)

    return await generate_text_async(
        prompt,
        temperature=temperature,
        top_p=top_p
    )


async def transform_multiple_async(
    requests: list[dict],
    max_concurrency: int = 3
) -> list[str]:
    """
    Generate multiple pieces of copy concurrently.

    max_concurrency controls the maximum number
    of simultaneous Gemini requests.
    """

    if max_concurrency < 1:
        raise ValueError("max_concurrency must be at least 1.")

    semaphore = asyncio.Semaphore(max_concurrency)

    async def generate_one(request_data: dict) -> str:
        async with semaphore:
            return await transform_tone_async(
                text=request_data["text"],
                tone=request_data["tone"],
                platform=request_data["platform"],
                length=request_data["length"],
                temperature=request_data.get("temperature", 0.7),
                top_p=request_data.get("top_p", 0.9)
            )

    results = await asyncio.gather(
        *(generate_one(item) for item in requests)
    )

    return results
