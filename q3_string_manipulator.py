def run():
    text = input("Enter a sentence: ")

    words = text.split()

    print("\nOriginal:", text)
    print("Characters (with spaces):", len(text))
    print("Characters (without spaces):", len(text.replace(" ", "")))
    print("Words:", len(words))
    print("UPPERCASE:", text.upper())
    print("lowercase:", text.lower())
    print("Title Case:", text.title())
    print("First word:", words[0] if words else "")
    print("Last word:", words[-1] if words else "")
    print("Reversed:", text[::-1])