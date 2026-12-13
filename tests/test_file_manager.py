
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.file_manager import save_copy
from src.history_manager import get_saved_copies


class TestFileManager(unittest.TestCase):

    def test_save_copy_creates_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = save_copy(
                text="Grab our millet mix today!",
                tone="playful",
                platform="instagram",
                length="short",
                output_dir=temp_dir
            )

            self.assertTrue(file_path.exists())
            self.assertTrue(file_path.is_file())

    def test_saved_copy_contains_metadata(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = save_copy(
                text="Grab our millet mix today!",
                tone="playful",
                platform="instagram",
                length="short",
                output_dir=temp_dir
            )

            content = file_path.read_text(encoding="utf-8")

            self.assertIn("Instagram", content)
            self.assertIn("Playful", content)
            self.assertIn("Short", content)
            self.assertIn("Grab our millet mix today!", content)

    def test_get_saved_copies_returns_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            output_folder = Path(temp_dir)

            (output_folder / "copy_one.txt").write_text(
                "First copy",
                encoding="utf-8"
            )

            (output_folder / "copy_two.txt").write_text(
                "Second copy",
                encoding="utf-8"
            )

            with patch(
                "src.history_manager.OUTPUT_FOLDER",
                output_folder
            ):
                files = get_saved_copies()

            self.assertEqual(len(files), 2)

    def test_get_saved_copies_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            output_folder = Path(temp_dir)

            with patch(
                "src.history_manager.OUTPUT_FOLDER",
                output_folder
            ):
                files = get_saved_copies()

            self.assertEqual(files, [])


if __name__ == "__main__":
    unittest.main()
