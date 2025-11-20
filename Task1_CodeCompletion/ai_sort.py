"""ai_sort.py
Example AI-suggested implementation (what Copilot/Tabnine might propose).
Commented for clarity.
"""
from typing import List, Dict, Any




def sort_dicts_ai(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
	"""AI-like concise implementation.


	This version assumes items have the key and uses lambda key. Instructor-friendly comments added.
	"""
	if not isinstance(data, list):
		raise TypeError("data must be a list of dictionaries")

	# Keep dictionaries that contain the key
	filtered = [d for d in data if isinstance(d, dict) and key in d]

	# Use a lambda key for sorting; place None values last using tuple trick
	return sorted(filtered, key=lambda x: (x.get(key) is None, x.get(key)), reverse=reverse)




# Quick example
if __name__ == "__main__":
	sample = [
		{"name": "a", "score": 10},
		{"name": "b", "score": 5},
		{"name": "d", "score": None},
	]
	print(sort_dicts_ai(sample, "score"))