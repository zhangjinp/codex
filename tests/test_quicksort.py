import unittest

from quicksort import quicksort, quicksort_in_place


class TestQuicksort(unittest.TestCase):
    def test_returns_sorted_copy(self) -> None:
        data = [3, 6, 1, 5, 2, 4]
        result = quicksort(data)

        self.assertEqual(result, [1, 2, 3, 4, 5, 6])
        self.assertEqual(data, [3, 6, 1, 5, 2, 4], "quicksort should not mutate input")

    def test_handles_duplicates_and_negatives(self) -> None:
        data = [0, -1, -1, 3, 2, 2, 5]
        self.assertEqual(quicksort(data), [-1, -1, 0, 2, 2, 3, 5])

    def test_handles_edge_cases(self) -> None:
        self.assertEqual(quicksort([]), [])
        self.assertEqual(quicksort([1]), [1])
        self.assertEqual(quicksort([1, 1, 1]), [1, 1, 1])

    def test_in_place_sorting(self) -> None:
        data = [10, 7, 8, 9, 1, 5]
        quicksort_in_place(data)
        self.assertEqual(data, [1, 5, 7, 8, 9, 10])

    def test_in_place_custom_bounds(self) -> None:
        data = [5, 4, 3, 2, 1]
        # Sort only a slice of the list and ensure the rest remains unchanged.
        quicksort_in_place(data, 1, 3)
        self.assertEqual(data, [5, 2, 3, 4, 1])


if __name__ == "__main__":
    unittest.main()
