from stats import word_count, char_count, sorted_dicts, sort_on
import sys

def get_book_text(path_to_book):
    with open(path_to_book) as f:
        return f.read()


def main():
    usage_msg = "Usage: python3 main.py <path_to_book>"

    if len(sys.argv) == 2:
        book = get_book_text(sys.argv[1])
        wordcount = word_count(book)

        chars = char_count(book.lower())
        freq_list = sorted_dicts(chars)

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(wordcount)
        print("--------- Character Count -------")
        for dict in freq_list:
            print(f"{dict["char"]}: {dict["num"]}")
        print("============= END ===============")
    else:
        print(usage_msg)
        sys.exit(1)

main()