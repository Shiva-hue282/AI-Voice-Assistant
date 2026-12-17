import unittest
from unittest.mock import patch
from commands import handle_command

class TestVoiceCommands(unittest.TestCase):
    @patch("commands.webbrowser.open")
    def test_google_open(self, mock_open):
        reply, keep = handle_command("please open google")
        self.assertTrue(keep)
        self.assertIn("Google", reply)
        mock_open.assert_called_once()

    @patch("commands.webbrowser.open")
    def test_search_variants(self, mock_open):
        reply, keep = handle_command("look up Python decorators")
        self.assertTrue(keep)
        self.assertIn("Searching Google", reply)
        mock_open.assert_called_once()

    @patch("commands.webbrowser.open")
    def test_song_search(self, mock_open):
        reply, keep = handle_command("play Believer by Imagine Dragons")
        self.assertTrue(keep)
        self.assertIn("YouTube", reply)
        mock_open.assert_called_once()

    def test_help(self):
        reply, keep = handle_command("help")
        self.assertTrue(keep)
        self.assertIn("Notepad", reply)

    def test_stop(self):
        reply, keep = handle_command("stop assistant")
        self.assertFalse(keep)

    @patch("commands.webbrowser.open")
    def test_question_fallback(self, mock_open):
        reply, keep = handle_command("what is artificial intelligence")
        self.assertTrue(keep)
        mock_open.assert_called_once()

if __name__ == "__main__":
    unittest.main()
