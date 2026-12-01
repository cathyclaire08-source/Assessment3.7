# Assessment 3.7: Sorting Algorithms

## Full Name
Cathrine Claire Rubio Cajes

## Arrays (Letters Only, Duplicates Removed)
* **Unsorted Array:** `['c', 'a', 't', 'h', 'r', 'i', 'n', 'e', 'l', 'u', 'b', 'o', 'j', 's']`
* **Sorted Array:** `['a', 'b', 'c', 'e', 'h', 'i', 'j', 'l', 'n', 'o', 'r', 's', 't', 'u']`

## Algorithm for the Sorting Process (Selection Sort)
1. Take the full name, keep only alphabetic letters, convert them to lowercase, and discard duplicate letters so each unique letter appears once.
2. Copy the unsorted array into a new list (`sorted_arr`) so the original unsorted array stays unchanged.
3. For each index `i` from `0` to `n - 2`:
   * Set `min_idx = i`.
   * Scan from index `j = i + 1` to `n - 1` to find the smallest remaining letter alphabetically.
   * If a smaller letter is found (`min_idx != i`), swap `sorted_arr[i]` and `sorted_arr[min_idx]`.
4. Return and print the sorted array.

## Sample Output
```text
Full Name: Cathrine Claire Rubio Cajes
Unsorted Array: ['c', 'a', 't', 'h', 'r', 'i', 'n', 'e', 'l', 'u', 'b', 'o', 'j', 's']
Sorted Array:   ['a', 'b', 'c', 'e', 'h', 'i', 'j', 'l', 'n', 'o', 'r', 's', 't', 'u']
```