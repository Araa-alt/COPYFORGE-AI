
from pathlib import Path


OUTPUT_FOLDER = Path("outputs")


def get_saved_copies():
    """
    Retrieve all previously saved copy files.
    """

    OUTPUT_FOLDER.mkdir(exist_ok=True)

    files = sorted(
        OUTPUT_FOLDER.glob("copy_*.txt"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    return files


def display_history():
    """
    Display previously saved copies.
    """

    files = get_saved_copies()

    print("\n" + "=" * 50)
    print("             COPY HISTORY")
    print("=" * 50)

    if not files:
        print("\nNo saved copies found.")
        return

    for index, file in enumerate(files, start=1):
        print(f"\n{index}. {file.name}")

    print("\n" + "=" * 50)

    while True:
        choice = input(
            "\nEnter a copy number to view it, or 0 to return: "
        ).strip()

        if choice == "0":
            return

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(files):
                selected_file = files[choice - 1]

                content = selected_file.read_text(
                    encoding="utf-8"
                )

                print("\n" + "=" * 50)
                print("             SAVED COPY")
                print("=" * 50)
                print(content)
                print("=" * 50)

                return

        print("Invalid choice. Please select a valid number.")
