from typing import List, Dict, Any




def sort_dicts_manual(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
	"""Sort a list of dictionaries by `key` using Python's built-in sorted.


	This is a clear manual implementation with error handling.
	"""
	if not isinstance(data, list):
		raise TypeError("data must be a list of dictionaries")


	# Filter out items that don't have the key to avoid KeyError
	valid_items = [d for d in data if isinstance(d, dict) and key in d]


	# Use stable sort; key function handles None values
	def sort_key(item):
		val = item.get(key)
		# Put None at the end
		return (val is None, val)


	return sorted(valid_items, key=sort_key, reverse=reverse)




# Example (for quick manual test)
if __name__ == "__main__":
	sample = [
		{"name": "a", "score": 10},
		{"name": "b", "score": 5},
		{"name": "c"}, # missing key is ignored
		{"name": "d", "score": None},
	]
	print(sort_dicts_manual(sample, "score"))