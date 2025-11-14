import random


class WordGuessingGame:
    def __init__(self, max_attempts=6):
        self.words = ['python', 'programming', 'computer', 'algorithm', 'database', 'function']
        self.secret_word = ''
        self.guessed_letters = set()
        self.max_attempts = max_attempts
        self.attempts_left = max_attempts
        self.current_display = []

    def select_word(self):
        """Select a random word from the predefined list"""
        self.secret_word = random.choice(self.words)
        self.current_display = ['_'] * len(self.secret_word)
        self.guessed_letters = set()
        self.attempts_left = self.max_attempts
        return self.secret_word

    def guess_letter(self, letter):
        """Process a letter guess and return whether it was correct"""
        if not letter or len(letter) != 1 or not letter.isalpha():
            return False, "Please enter a single letter"

        letter = letter.lower()

        if letter in self.guessed_letters:
            return False, "You already guessed that letter"

        self.guessed_letters.add(letter)

        if letter in self.secret_word:
            # Reveal the letter in all positions
            for i, char in enumerate(self.secret_word):
                if char == letter:
                    self.current_display[i] = letter
            return True, "Correct guess!"
        else:
            self.attempts_left -= 1
            return False, f"Wrong guess! Attempts left: {self.attempts_left}"

    def is_word_guessed(self):
        """Check if the entire word has been guessed"""
        return '_' not in self.current_display

    def is_game_over(self):
        """Check if the game is over (won or lost)"""
        return self.is_word_guessed() or self.attempts_left <= 0

    def get_display_word(self):
        """Get the current state of the word with guessed letters revealed"""
        return ' '.join(self.current_display)

    def get_game_status(self):
        """Get current game status"""
        return {
            'display_word': self.get_display_word(),
            'attempts_left': self.attempts_left,
            'guessed_letters': sorted(self.guessed_letters),
            'is_guessed': self.is_word_guessed(),
            'game_over': self.is_game_over()
        }


def main():
    """Main function to run the game"""
    game = WordGuessingGame()
    game.select_word()

    print("Welcome to the Word Guessing Game!")
    print(f"Guess the word: {game.get_display_word()}")
    print(f"You have {game.attempts_left} attempts.")

    while not game.is_game_over():
        guess = input("\nEnter a letter: ").strip()

        correct, message = game.guess_letter(guess)
        print(message)
        print(f"Word: {game.get_display_word()}")
        print(f"Attempts left: {game.attempts_left}")
        print(f"Guessed letters: {', '.join(sorted(game.guessed_letters))}")

    if game.is_word_guessed():
        print(f"\nCongratulations! You guessed the word: {game.secret_word}")
    else:
        print(f"\nGame Over! The word was: {game.secret_word}")


if __name__ == "__main__":
    main()