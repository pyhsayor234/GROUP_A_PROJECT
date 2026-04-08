from collections import deque

def search_word(file_name, index, word, max_results=100):
    """
    Fast exact search using inverted index.
    Returns up to max_results rows.
    """
    word = word.lower()
    results = []

    if word not in index:
        return results

    # Use set for faster lookup
    line_numbers = set(index[word][:max_results])

    with open(file_name, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i in line_numbers:
                results.append(line.strip().split(","))
                if len(results) >= max_results:
                    break

    return results


def bfs_search(file_name, index, query, max_results=100):
    """
    BFS-based search to find related rows.
    Returns up to max_results rows.
    """
    query = query.lower()
    visited = set()
    queue = deque()
    results = []

    if query not in index:
        return results

    # Start from rows containing the query
    for row_id in index[query]:
        queue.append(row_id)
        visited.add(row_id)

    while queue and len(results) < max_results:
        current = queue.popleft()
        results.append(current)

        # Explore neighbors (rows sharing any word)
        for word, row_ids in index.items():
            if current in row_ids:
                for neighbor in row_ids:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)

    # Read file once
    with open(file_name, "r", encoding="utf-8") as f:
        lines = f.readlines()

    output = []
    for row_id in results:
        if row_id < len(lines):  # safety check
            row = lines[row_id].strip().split(",")
            output.append(row)

    return output