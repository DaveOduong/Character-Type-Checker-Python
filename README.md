# Character Type Checker (Python)

A simple Python program that determines whether a given character is a vowel, consonant, or not an alphabet.

## How It Works

1. Accepts a single character as input.
2. Checks whether the input contains exactly one alphabetic character.
3. Returns **Not an alphabet** if the input is invalid or contains a non-letter.
4. Converts the character to lowercase for case-insensitive checking.
5. Identifies vowels (`a, e, i, o, u`) and classifies all other letters as consonants.

## Usage

Run the script:

```bash
python char_type.py
```

## Example

```text
E -> Vowel
k -> Consonant
9 -> Not an alphabet
```

## Technical Details

- **Language:** Python 3
- **Function:** `char_type(ch)`
- **Input validation:** Uses `len()` and `isalpha()`.
- **Case handling:** Uses `lower()` for case-insensitive comparison.
- **Classification:** Uses a set for vowel membership testing.
- **Return type:** String.
- **Time complexity:** O(1) for single-character input.
- **Space complexity:** O(1)
