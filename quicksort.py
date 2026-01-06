"""Simple implementations of the quicksort algorithm.

The module exposes two functions:

* ``quicksort`` returns a new sorted list without modifying the input.
* ``quicksort_in_place`` sorts a list in place using the classic Lomuto
  partition scheme.
"""

from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def quicksort(items: Sequence[T]) -> List[T]:
    """Return a new list containing the elements of ``items`` in sorted order.

    This implementation uses a simple recursive algorithm that chooses the
    middle element as the pivot. Duplicate values are collected in a single
    pass to keep the algorithm concise and to avoid unnecessary recursion on
    equal elements.
    """
    if len(items) <= 1:
        return list(items)

    pivot_index = len(items) // 2
    pivot = items[pivot_index]

    lower: List[T] = []
    equal: List[T] = []
    higher: List[T] = []

    for value in items:
        if value < pivot:
            lower.append(value)
        elif value > pivot:
            higher.append(value)
        else:
            equal.append(value)

    return quicksort(lower) + equal + quicksort(higher)


def quicksort_in_place(items: List[T], low: int | None = None, high: int | None = None) -> None:
    """Sort ``items`` in place using quicksort.

    Args:
        items: The list to sort. Sorting happens in place.
        low: Optional lower index bound for the current partition.
        high: Optional upper index bound for the current partition.
    """
    if low is None or high is None:
        low, high = 0, len(items) - 1

    if low >= high:
        return

    pivot_index = _partition(items, low, high)
    quicksort_in_place(items, low, pivot_index - 1)
    quicksort_in_place(items, pivot_index + 1, high)


def _partition(items: List[T], low: int, high: int) -> int:
    """Partition the list using the Lomuto scheme."""
    pivot = items[high]
    i = low
    for j in range(low, high):
        if items[j] <= pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    items[i], items[high] = items[high], items[i]
    return i


if __name__ == "__main__":
    sample = [10, 7, 8, 9, 1, 5]
    print("Original:", sample)

    print("quicksort:", quicksort(sample))

    quicksort_in_place(sample)
    print("quicksort_in_place:", sample)
