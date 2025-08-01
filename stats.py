def get_word_count(content):
    num_words = len(content.split())
    return num_words

def get_individual_char_count(content):
    individual_char_count = {}
    for char in content:
        char = char.lower()
        if individual_char_count.get(char, 0):
            individual_char_count[char] += 1
        else:
            individual_char_count[char] = 1
    return individual_char_count


def sort_by_occurence(count):
    count_as_list = list(count.items())
    count_as_list.sort(key=lambda x: x[1], reverse=True)
    return {char: occurence for char, occurence in count_as_list}