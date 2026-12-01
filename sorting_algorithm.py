def extract_unique_letters(name: str) -> list[str]:
    seen = set()
    unique_letters = []
    for ch in name:
        if ch.isalpha():
            letter = ch.lower()
            if letter not in seen:
                seen.add(letter)
                unique_letters.append(letter)
    return unique_letters


def selection_sort(arr: list[str]) -> list[str]:
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if sorted_arr[j] < sorted_arr[min_idx]:
                min_idx = j
        if min_idx != i:
            sorted_arr[i], sorted_arr[min_idx] = sorted_arr[min_idx], sorted_arr[i]
    return sorted_arr


def main() -> None:
    full_name = "Cathrine Claire Rubio Cajes"
    unsorted_array = extract_unique_letters(full_name)
    sorted_array = selection_sort(unsorted_array)

    print("Full Name:", full_name)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:  ", sorted_array)


if __name__ == "__main__":
    main()
