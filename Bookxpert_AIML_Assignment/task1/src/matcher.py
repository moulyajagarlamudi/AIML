try:
    from rapidfuzz import process, fuzz
except ImportError:
    print("RapidFuzz not installed. Please run: pip install rapidfuzz")

def find_matches(input_name, dataset, limit=5):
    """
    Finds the most similar names from the dataset for the given input_name.
    
    Args:
        input_name (str): The name to search for.
        dataset (list): List of names to search within.
        limit (int): Number of top matches to return.
        
    Returns:
        list of tuples: Each tuple contains (matched_name, score, index).
    """
    if not input_name:
        return []
        
    # extract returns a list of tuples (match, score, index)
    matches = process.extract(
        input_name, 
        dataset, 
        scorer=fuzz.WRatio, 
        limit=limit
    )
    return matches
