import unittest

from algorithms import (
    merge_sort,
    knapsack,
    dijkstra,
    get_path,
    nearest_neighbor
)


class TestCourierAlgorithms(unittest.TestCase):

    def test_merge_sort(self):
        parcels = [
            {"id": "P1", "priority": 2, "deadline": 3},
            {"id": "P2", "priority": 5, "deadline": 1},
            {"id": "P3", "priority": 3, "deadline": 2}
        ]

        result = merge_sort(parcels)

        self.assertEqual(
            [p["id"] for p in result],
            ["P2", "P3", "P1"]
        )

    def test_knapsack(self):
        parcels = [
            {"id": "P1", "weight": 2, "value": 30},
            {"id": "P2", "weight": 3, "value": 40},
            {"id": "P3", "weight": 4, "value": 50}
        ]

        selected, weight, value, dp = knapsack(parcels, 5)

        self.assertEqual(weight, 5)
        self.assertEqual(value, 70)

    def test_dijkstra(self):
        graph = {
            "A": {"B": 4, "C": 2},
            "B": {"A": 4, "C": 1},
            "C": {"A": 2, "B": 1}
        }

        distances, previous = dijkstra(graph, "A")

        self.assertEqual(distances["B"], 3)
        self.assertEqual(distances["C"], 2)

    def test_shortest_path(self):
        previous = {
            "A": None,
            "B": "A",
            "C": "B"
        }

        path = get_path(previous, "A", "C")

        self.assertEqual(path, ["A", "B", "C"])

    def test_nearest_neighbor(self):
        graph = {
            "Depot": {"A": 2, "B": 5},
            "A": {"Depot": 2, "B": 3},
            "B": {"Depot": 5, "A": 3}
        }

        route, path, distance = nearest_neighbor(
            graph, "Depot", ["A", "B"]
        )

        self.assertEqual(route[0], "Depot")
        self.assertEqual(route[-1], "Depot")
        self.assertEqual(distance, 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)