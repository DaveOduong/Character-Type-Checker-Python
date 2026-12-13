def char_type(ch):
    if len(ch) != 1 or not ch.isalpha():
        return "Not an alphabet"
    return "Vowel" if ch.lower() in {"a", "e", "i", "o", "u"} else "Consonant"


if __name__ == "__main__":
    user_input = input("Enter a single English alphabetic character: ").strip()
    print(f"{user_input} -> {char_type(user_input)}")
