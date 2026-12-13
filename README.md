# Character Type Checker (Python)

A Python command-line program that identifies whether an entered character is a vowel, consonant, or not an alphabet.

## How It Works

1. Prompts the user to enter a single English alphabetic character.
2. Removes leading and trailing whitespace using `strip()`.
3. Validates that the input contains exactly one alphabetic character.
4. Converts the character to lowercase for case-insensitive checking.
5. Classifies the character as a **Vowel**, **Consonant**, or **Not an alphabet**.

## Usage

Run the script:

```bash
python char_type.py
```

## Example Outputs

```text
Enter a single English alphabetic character: E
E -> Vowel

Enter a single English alphabetic character: k
k -> Consonant

Enter a single English alphabetic character: 9
9 -> Not an alphabet

Enter a single English alphabetic character: ab
ab -> Not an alphabet
```

## Technical Details

- **Language:** Python 3
- **Function:** `char_type(ch)`
- **Input:** User-provided string.
- **Validation:** Uses `len()` and `isalpha()`.
- **Case handling:** Uses `lower()`.
- **Vowel checking:** Uses set membership.
- **Return type:** String.
- **Time complexity:** O(1) for single-character input.
- **Space complexity:** O(1)
