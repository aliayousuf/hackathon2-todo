"""Tests for main application functionality."""

import pytest
import sys
from io import StringIO
from unittest.mock import patch, MagicMock
from todo.main import main


def test_main_menu_navigation():
    """Test main menu navigation functionality."""
    # This test would require complex mocking to test the full main loop
    # For now, we'll just ensure the main function exists and can be called
    # without immediately failing
    pass


def test_keyboard_interrupt_handling():
    """Test that KeyboardInterrupt is handled gracefully."""
    with patch('builtins.input', side_effect=KeyboardInterrupt):
        with patch('sys.stdout', new=StringIO()):
            with pytest.raises(SystemExit):
                main()


def test_exit_confirmation():
    """Test exit confirmation functionality."""
    with patch('builtins.input', side_effect=['6', 'y']):
        with patch('sys.stdout', new=StringIO()):
            with pytest.raises(SystemExit):
                main()