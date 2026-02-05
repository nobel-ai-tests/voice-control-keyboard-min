import unittest
from unittest.mock import MagicMock, patch
import voice_controller
import io
import contextlib

class TestVoiceControllerLogic(unittest.TestCase):

    @patch('voice_controller.keyboard')
    def test_handle_command(self, mock_keyboard):
        
        # Test 'ok'
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            voice_controller.handle_command("ok")
        output = f.getvalue()
        self.assertIn("Typed: ok", output)
        self.assertIn("Executed: Key.enter", output)
        
        # Test 'enter'
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            voice_controller.handle_command("enter")
        output = f.getvalue()
        self.assertIn("Executed: Key.enter", output)
        
        # Test 'clear all'
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            with patch('voice_controller.time.time', side_effect=[0, 0, 6]):
                voice_controller.handle_command("clear all")
        output = f.getvalue()
        self.assertIn("Clearing for 5 seconds...", output)
        self.assertIn("Executed: Key.backspace", output)
        self.assertIn("Executed: 5s Backspace Clear", output)
        
        # Test general speech
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            voice_controller.handle_command("hello world")
        output = f.getvalue()
        self.assertIn("Typed: hello world", output)
        
        # Test 'stop'
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            voice_controller.handle_command("stop")
        output = f.getvalue()
        self.assertIn("Executed: Key.esc", output)
        
        # Test 'quit'
        result = voice_controller.handle_command("quit")
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()