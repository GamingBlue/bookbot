import sys
from stats import get_num_words
from stats import get_num_letters, sort_dict, sort_on

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) <=1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    link= sys.argv[1]
    text=get_book_text(link)
    print("============ BOOKBOT ============")
    print(f'Analyzing book found at {link}...')
    print("----------- Word Count ----------")
    print(f'Found {get_num_words(text)} total words')
    print("--------- Character Count -------")
    dict=sort_dict(get_num_letters(text))
    for x in dict:
        if x["char"].isalpha():
            print(f'{x["char"]}: {x["num"]}')
    print("============= END ===============")
    
main()




