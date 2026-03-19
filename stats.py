def get_num_words(text):
    words = text.split()
    return len(words)


def get_chars_dict(text):
    res = []
    chars = {}

    for char in text:
        char = char.lower()
        if char in chars:
            chars[char] += 1
            for item in res:
                if item["char"] == char:
                    item["num"] = chars[char]
                    break
        else:
            chars[char] = 1
            res.append({"char": char, "num": chars[char]})

    return res

def sort_on(items):
    return items["num"]

