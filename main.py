import sys
from stats import get_word_count, get_individual_char_count, sort_by_occurence

def get_sys_arguments():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    return sys.argv[1]


def get_book_text(filepath):
    with open(filepath) as file:
        file_contents = file.read()
        return file_contents
        

def main():
    file_path = get_sys_arguments()
    file_content = get_book_text(file_path)
    word_count = get_word_count(file_content)
    individual_char_count = get_individual_char_count(file_content)
    sorted_occurence = sort_by_occurence(individual_char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for el, occurence in sorted_occurence.items():
        if el.isalpha():
            print(f"{el}: {occurence}")
    print("============= END ===============")

main()