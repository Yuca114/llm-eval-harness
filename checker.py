text = "Hola. Bue. Frank. Millie. How."
target = 5

def count_sentences(text):
    parts = text.split(".")
    sentence_count = 0
    for part in parts:
        if part != "":
            sentence_count += 1
    return sentence_count

#print(count_sentences(text))

def check_sentence_count(text, target):
    sentence_count = count_sentences(text)
    return sentence_count == target

#print(check_sentence_count(text, target))

def count_items(text):
    items = text.split(",")
    item_count = 0
    for item in items:
        if item.strip() != "":
            item_count += 1
    return item_count

def check_item_count(text, target):
    item_count = count_items(text)
    return item_count == target

#print(check_item_count("Python, Java, C++, JavaScript, Ruby", 5))  # Output: True

#print(count_items("Python, Java, C++, JavaScript, Ruby"))  # Output: 5