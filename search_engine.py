# search_engine.py
def search_word(file_name, index, word, max_results=100):
    """
    Search for a word in the CSV efficiently.
    Returns up to max_results rows.
    """
    word = word.lower()
    results = []

    if word not in index:
        return results

    line_numbers = index[word][:max_results]

    with open(file_name, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i in line_numbers:
                results.append(line.strip().split(","))
                if len(results) >= max_results:
                    break

    return results