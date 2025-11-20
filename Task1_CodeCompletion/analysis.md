Comparison of manual_sort.py vs ai_sort.py


Both implementations produce the same sorted output for valid inputs. The manual implementation uses a named function
for the sort key and explicitly filters items missing the sort key. The AI version is more concise, using a
lambda inside `sorted` and the same filtering step.


Efficiency: Both versions call Python's built-in `sorted`, which has O(n log n) time complexity. The differences are
micro-level: the manual version defines a local function `sort_key` and the AI version uses a lambda. In CPython,
lambda vs def has negligible performance difference compared to the O(n log n) work done by sorting. Both
implementations create an intermediate filtered list, which uses O(n) extra memory. If memory is critical, an
iterator could be used, but `sorted` requires a sequence, so the intermediate list is typical.


Readability and maintainability: The manual version is slightly more explicit and may be clearer to novice readers.
The AI version is compact and acceptable for experienced developers. For this assignment, I recommend the manual
version for clarity in submissions; performance is practically identical for typical dataset sizes.