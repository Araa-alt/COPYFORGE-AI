
from pydantic import ValidationError

from src.copywriter import transform_tone
from src.gemini_client import close_sync_client
from src.file_manager import save_copy
from src.history_manager import display_history


TONES = [
    "professional",
    "casual",
    "playful",
    "persuasive",
    "friendly",
    "witty",
    "formal",
    "emotional",
    "luxury",
    "minimalist"
]

PLATFORMS = [
    "instagram",
    "linkedin",
    "x",
    "facebook",
    "email"
]

LENGTHS = [
    "short",
    "medium",
    "long"
]


def display_banner():
    print("\n" + "=" * 50)
    print("             COPYFORGE-AI")
    print("       Your AI Copywriting Assistant")
    print("=" * 50)


def choose_option(title, options):
    print(f"\n{title}")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option.capitalize()}")

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(options):
                return options[choice - 1]

        print("Invalid choice. Please select a valid number.")


def get_original_text():
    print("\nEnter your original text.")
    print("Type END on a new line when you are finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


def generate_copy(text, tone, platform, length):
    print("\n" + "-" * 50)
    print("Generating your copy...")
    print("-" * 50)

    try:
        result = transform_tone(
            text=text,
            tone=tone,
            platform=platform,
            length=length
        )

        if not result.strip():
            print("\nNo text was generated. Please try again.")
            return False

        print("\nYOUR GENERATED COPY")
        print("=" * 50)
        print(result)
        print("=" * 50)

        save_choice = input(
            "\nWould you like to save this copy? (y/n): "
        )

        if save_choice.strip().lower() == "y":
            file_path = save_copy(
                text=result,
                tone=tone,
                platform=platform,
                length=length
            )

            print("\nCopy saved successfully!")
            print(f"Location: {file_path.resolve()}")

        return True

    except ValidationError as error:
        print("\nInput validation error:")

        for issue in error.errors():
            print(f"- {issue['msg']}")

    except Exception as error:
        print(f"\nSomething went wrong: {error}")

    return False


def run_copywriting_session():
    text = get_original_text()

    if not text:
        print("\nYou haven't entered any text.")
        return

    tone = choose_option("Choose your desired tone:", TONES)
    platform = choose_option("Choose your target platform:", PLATFORMS)
    length = choose_option("Choose your desired output length:", LENGTHS)

    while True:
        generate_copy(text, tone, platform, length)

        print("\nWhat would you like to do next?")
        print("1. Regenerate")
        print("2. Try another tone")
        print("3. Start a new copy")
        print("4. Return to main menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            continue

        elif choice == "2":
            tone = choose_option("Choose another tone:", TONES)

        elif choice == "3":
            return

        elif choice == "4":
            return

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


def main():
    display_banner()

    try:
        while True:
            print("\nMAIN MENU")
            print("1. Generate new copy")
            print("2. View saved copies")
            print("3. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                run_copywriting_session()

            elif choice == "2":
                display_history()

            elif choice == "3":
                print("\nThank you for using COPYFORGE-AI!")
                break

            else:
                print("Invalid choice. Please select 1, 2, or 3.")

    except (KeyboardInterrupt, EOFError):
        print("\n\nCOPYFORGE session interrupted.")

    finally:
        close_sync_client()
        print("\nCOPYFORGE-AI closed.")


if __name__ == "__main__":
    main()
