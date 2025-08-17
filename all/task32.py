# Given a pattern and a string str, find if str follows the same pattern.
# Here follow means a full match, such that there is a bijection between a letter in pattern
# and a non-empty word in str.

# pattern = "abba", str = "dog cat cat dog" should return true.
# pattern = "abba", str = "dog cat cat fish" should return false.
# pattern = "aaaa", str = "dog cat cat dog" should return false.
# pattern = "abba", str = "dog dog dog dog" should return false.
# pattern = "abbacd", str = "dog cat cat dog god hat" should return true.

def wordPattern(pattern, string):
    words = string.split(" ")
    
    # lenfths dont match 
    if(len(words) != len(pattern)):
        return False

    # two dictionaries to map each other
    patternDict = dict()
    strDict = dict()

    # iterate and find if they are mapped to each other(default: true)
    # if not return false
    for i in range(len(words)):
        chPattern = pattern[i]
        word = words[i]

        # char to word mapping and chk
        if chPattern in patternDict:
            #if it exists check if it is mapped correctly
            if(patternDict[chPattern] != word):
                return False
        #but if it does not exist map em
        else:
            patternDict[chPattern] = word

        # word to char mapping and chk
        if word in strDict:
            #if it exists check if it is mapped correctly
            if(strDict[word] != chPattern):
                return False
        #but if it does not exist map em
        else:
            strDict[word] = chPattern

    return True
# Example usage
print(wordPattern("abba", "dog cat cat dog"))        # Output: True
print(wordPattern("abba", "dog cat cat fish"))       # Output: False
print(wordPattern("aaaa", "dog cat cat dog"))        # Output: False
print(wordPattern("abba", "dog dog dog dog"))        # Output: False
print(wordPattern("abbacd", "dog cat cat dog god hat"))  # Output: True