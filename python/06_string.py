
# EXERCISE 0
a = ""
length = len(a)

b = "it's ok"
length = len(b)

c = 'it\'s ok'
length = len(c)
q0.c.check()

e = '\n'
length = len(e)


# EXERCISE 1
def is_valid_zip(zip_code):
    """Returns whether the input string is a valid (5 digit) zip code
    """
    if len(zip_code) != 5:
        return False
    if not zip_code.isdigit():
        return False
    return True


# EXERCISE 2
def word_search(doc_list, keyword):
    """
    Takes a list of documents (each document is a string) and a keyword. 
    Returns list of the index values into the original list for all documents 
    containing the keyword.

    Example:
    doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
    >>> word_search(doc_list, 'casino')
    >>> [0]
    """
    result = []
    keyword = keyword.lower()
    for i, doc in enumerate(doc_list):
        words = [w.strip('.').strip(',') for w in doc.lower().split()]
        if keyword in words:
            result.append(i)
    return result



# EXERCISE 3
def multi_word_search(doc_list, keywords):
    """
    Takes list of documents (each document is a string) and a list of keywords.  
    Returns a dictionary where each key is a keyword, and the value is a list of indices
    (from doc_list) of the documents containing that keyword

    >>> doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
    >>> keywords = ['casino', 'they']
    >>> multi_word_search(doc_list, keywords)
    {'casino': [0, 1], 'they': [1]}
    """
    return {keyword: word_search(doc_list, keyword) for keyword in keywords}
