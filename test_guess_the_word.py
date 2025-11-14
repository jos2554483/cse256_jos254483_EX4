import pytest
from guess_the_word import WordGuessingGame


class TestWordGuessingGame:

    def test_word_selection_from_list(self):
        """Test that the game selects a word from the predefined list"""
        game = WordGuessingGame()
        selected_word = game.select_word()

        assert selected_word in game.words
        assert len(selected_word) > 0
        assert game.secret_word == selected_word

    def test_initial_game_state(self):
        """Test initial game state after word selection"""
        game = WordGuessingGame()
        game.select_word()

        status = game.get_game_status()

        assert status['attempts_left'] == 6
        assert len(status['guessed_letters']) == 0
        assert status['is_guessed'] == False
        assert status['game_over'] == False
        assert '_' in status['display_word']

    def test_correct_letter_guess(self):
        """Test processing a correct letter guess"""
        game = WordGuessingGame()
        # Force a specific word for testing
        game.words = ['python']
        game.select_word()

        # Guess 'p' which is in 'python'
        correct, message = game.guess_letter('p')

        assert correct == True
        assert "Correct" in message
        assert game.attempts_left == 6  # Should not decrease
        assert 'p' in game.guessed_letters
        assert 'p' in game.get_display_word().lower()

    def test_incorrect_letter_guess(self):
        """Test processing an incorrect letter guess"""
        game = WordGuessingGame()
        game.words = ['python']
        game.select_word()

        initial_attempts = game.attempts_left

        # Guess 'z' which is not in 'python'
        correct, message = game.guess_letter('z')

        assert correct == False
        assert "Wrong" in message
        assert game.attempts_left == initial_attempts - 1
        assert 'z' in game.guessed_letters

    def test_invalid_guess(self):
        """Test processing invalid guesses"""
        game = WordGuessingGame()
        game.select_word()

        # Test empty input
        correct, message = game.guess_letter('')
        assert correct == False
        assert "single letter" in message

        # Test multiple characters
        correct, message = game.guess_letter('ab')
        assert correct == False
        assert "single letter" in message

        # Test non-letter
        correct, message = game.guess_letter('1')
        assert correct == False
        assert "single letter" in message

    def test_duplicate_guess(self):
        """Test that duplicate guesses are handled properly"""
        game = WordGuessingGame()
        game.words = ['python']
        game.select_word()

        # First guess
        game.guess_letter('p')
        initial_guessed_count = len(game.guessed_letters)

        # Same guess again
        correct, message = game.guess_letter('p')

        assert correct == False
        assert "already guessed" in message
        assert len(game.guessed_letters) == initial_guessed_count

    def test_word_completion(self):
        """Test that the game correctly detects when the word is fully guessed"""
        game = WordGuessingGame()
        game.words = ['cat']  # Simple word for testing
        game.select_word()

        # Word should not be guessed initially
        assert not game.is_word_guessed()

        # Guess all letters
        game.guess_letter('c')
        game.guess_letter('a')
        game.guess_letter('t')

        # Word should now be guessed
        assert game.is_word_guessed()
        assert game.is_game_over()

    def test_game_over_by_attempts(self):
        """Test that game ends when attempts run out"""
        game = WordGuessingGame(max_attempts=2)
        game.words = ['python']
        game.select_word()

        # Make wrong guesses until attempts run out
        game.guess_letter('x')
        assert not game.is_game_over()

        game.guess_letter('z')

        # Should be game over now
        assert game.is_game_over()
        assert not game.is_word_guessed()