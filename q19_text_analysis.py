def count_words(text):
    return len(text.split())

def count_vowels(text):
    return sum(1 for c in text.lower() if c in "aeiou")

def count_consonants(text):
    return sum(1 for c in text.lower() if c.isalpha() and c not in "aeiou")

def reverse_text(text):
    return text[::-1]

def is_palindrome(text):
    t = text.replace(" ", "").lower()
    return t == t[::-1]

def remove_vowels(text):
    return "".join(c for c in text if c.lower() not in "aeiou")

def word_frequency(text):
    words = text.lower().split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq

def longest_word(text):
    words = text.split()
    return max(words, key=len) if words else ""

def run():
    text = input("Enter text: ")

    print("\n=== TEXT ANALYSIS ===")
    print("Words:", count_words(text))
    print("Vowels:", count_vowels(text))
    print("Consonants:", count_consonants(text))
    print("Reversed:", reverse_text(text))
    print("Palindrome:", "Yes" if is_palindrome(text) else "No")
    print("Without vowels:", remove_vowels(text))

    lw = longest_word(text)
    print(f"Longest word: {lw} ({len(lw)} letters)")

    freq = word_frequency(text)
    print("Word Frequency:", freq)