def word_count(book):
    words_in_book = len(book.split())
    return f"Found {words_in_book} total words"

def char_count(text):
    char_dictionary = {}
    for char in text:
        if char not in char_dictionary:
            char_dictionary[char] = 1
        else:
            char_dictionary[char] += 1
    return char_dictionary

def sort_on(key):
    return key["num"]


def sorted_dicts(chardict):
    result = []
    for item in chardict:
        if item.isalpha():
            result.append({"char": item, "num": chardict[item]})
    result.sort(reverse=True, key=sort_on)
    return result



"""
 sorted_dicts is supposed to do two things:
 1. take the dictionary of characters and their counts
 2. return a SORTED LIST of dictionaries.

 So we know we are returning a list, where each item is a dictionary.
 each dictionary should have 2 key value pairs, so each dictionary's size is only 2
 example: {"char": "a", "num": 2492}

 In the example the dictionary has "char" and "num" as keys, and "a" and "2492" as values.
 So if we do 
    print(f"{sorted_dict["char"]}: {sorted_dict["num"]}")
 It should look like this:
    a: 2492

 So let's go back to what the inputs are: a dictionary. We have to use a helper function to help sort the dictionary.

 When we make this dictionary in char_count() we get the count of the characters in the order they appear in the book, 
 not in order of frequency. We want the letter with the most frequency at the top of our list, and the letter with the 
 least frequency at the bottom of our list. This is why we use the sort() function with the reverse flag set to true (reverse=true)
 This is where our helper function comes in.

 sort_on takes a dictionary, looks through it to find the "num" key and returns its value.

 the Python built in sort() method has a flag, "key" which it can use to determine how to sort a list.

 So
 1. Expand the char_count dictionary by taking the key (letter) and turning it into the value of a new key (char), and ALSO taking the value (frequency of letter) and making that the value of another new key (num)
 2. Do that with each key-value pair in char_count's dictionary, creating a dictionary of size 2 with each letter. It should look like {"char": letter, "num": frequency of letter}
 3. Add each new tiny dictionary into a LIST of dictionaries.
 4. Sort the list with reverse=true, and key=sort_on
 5. Return the newly modified list

"""