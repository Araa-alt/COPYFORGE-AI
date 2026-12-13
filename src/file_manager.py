
from pathlib import Path
from datetime import datetime


def save_copy(text, tone, platform, length, output_dir="outputs"):
    """
    Save generated copy with its generation details.
    """

    output_folder = Path(output_dir)
    output_folder.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"copy_{platform}_{tone}_{timestamp}.txt"

    file_path = output_folder / filename

    content = f"""
COPYFORGE-AI
==============================

Platform: {platform.capitalize()}
Tone: {tone.capitalize()}
Length: {length.capitalize()}
Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

GENERATED COPY
==============================

{text}

==============================
Generated using COPYFORGE-AI
"""

    file_path.write_text(content.strip(), encoding="utf-8")

    return file_path
