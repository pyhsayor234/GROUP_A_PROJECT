# index_builder.py
def build_index(file_name): #define a function to build an index from the CSV file
    """
    Build a memory-efficient inverted index:
    word -> list of line numbers
    """
    index = {}#initialize an empty dictionary to store the index

    with open(file_name, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f):
            row = line.strip().split(",")
            for cell in row:
                for word in cell.lower().split():
                    if word not in index:
                        index[word] = []
                    index[word].append(line_number)

    return index