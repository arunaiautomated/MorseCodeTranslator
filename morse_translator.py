# Task 11: Bi-Directional Morse Code Translator
# Description:
# This Python program allows users to encode text into Morse code 
# and decode Morse code back into readable English.
# It supports letters, numbers, and basic punctuation.

# Morse code dictionary
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----',
    ',': '--..--', '.': '.-.-.-', '?': '..--..', '!': '-.-.--', '/': '-..-.',
    '-': '-....-', '(': '-.--.', ')': '-.--.-', '@': '.--.-.', '&': '.-...',
    ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '"': '.-..-.',
    "'": '.----.', '_': '..--.-'
}

# Reverse dictionary for decoding
REVERSE_MORSE_DICT = {value: key for key, value in MORSE_CODE_DICT.items()}


def text_to_morse(text):
    """Convert English text to Morse code."""
    morse_code = []
    for char in text.upper():
        if char == ' ':
            morse_code.append('/')  # Use '/' to separate words
        elif char in MORSE_CODE_DICT:
            morse_code.append(MORSE_CODE_DICT[char])
        else:
            morse_code.append('?')  # Unknown character
    return ' '.join(morse_code)


def morse_to_text(morse):
    """Convert Morse code to English text."""
    words = morse.split(' / ')  # Split Morse words by '/'
    decoded_text = []

    for word in words:
        letters = word.split()
        decoded_word = ''
        for code in letters:
            decoded_word += REVERSE_MORSE_DICT.get(code, '?')
        decoded_text.append(decoded_word)

    return ' '.join(decoded_text)


def main():
    print("===== Morse Code Translator =====")
    print("1. Text to Morse")
    print("2. Morse to Text")
    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == '1':
        text = input("Enter text to convert: ")
        result = text_to_morse(text)
        print("\nMorse Code:")
        print(result)

    elif choice == '2':
        morse = input("Enter Morse code (use '/' for space): ")
        result = morse_to_text(morse)
        print("\nDecoded Text:")
        print(result)

    else:
        print("Invalid choice. Please enter 1 or 2.")

    print("-" * 72)


if __name__ == "__main__":
    main()
