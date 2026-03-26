import string

def are_anagrams(text1, text2):
    """
    Checks if two phrases are anagrams.
    Ignores spaces, punctuation, and case.
    """
    def clean_text(text):
        # Remove spaces, punctuation and convert to lowercase
        translator = str.maketrans('', '', string.punctuation + ' ')
        return text.lower().translate(translator)
    
    clean1 = clean_text(text1)
    clean2 = clean_text(text2)
    
    return sorted(clean1) == sorted(clean2)

def main():
    print("=== Anagram Checker (phrases) ===")
    print("(Spaces and punctuation are ignored)\n")
    
    text1 = input("Enter the first phrase: ")
    text2 = input("Enter the second phrase: ")
    
    if are_anagrams(text1, text2):
        print(f"\n '{text1}' and '{text2}' are anagrams!")
    else:
        print(f"\n '{text1}' and '{text2}' are not anagrams.")

if __name__ == "__main__":
    main()