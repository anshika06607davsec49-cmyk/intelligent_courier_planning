import random

from algorithms import (
    merge_sort,
    knapsack,
    dijkstra,
    nearest_neighbor,
    performance_test
)

from sample_data import (
    parcels,
    graph,
    BOX_CAPACITY,
    START_LOCATION
)


def display_parcels(data):
    print("\nID     Weight   Value   Priority   Deadline   Destination")
    print("-" * 70)

    for p in data:
        print(
            f"{p['id']:<7}"
            f"{p['weight']:<9}"
            f"{p['value']:<8}"
            f"{p['priority']:<11}"
            f"{p['deadline']:<11}"
            f"{p['destination']}"
        )


def main():

    print("=" * 65)
    print("       INTELLIGENT COURIER PLANNING SYSTEM")
    print("=" * 65)

    # PHASE 1: DISPLAY PARCEL DATA
    print("\nPHASE 1: COURIER PROBLEM DESIGN")
    print("Total parcels:", len(parcels))
    print("Box capacity:", BOX_CAPACITY, "kg")

    display_parcels(parcels)

    # PHASE 2: SORTING
    print("\nPHASE 2: PACKAGE PRIORITIZATION")

    sorted_parcels = merge_sort(parcels)

    print("\nSorted parcels (Priority and Deadline):")
    display_parcels(sorted_parcels)

    # PHASE 3: DYNAMIC PROGRAMMING
    print("\nPHASE 3: OPTIMIZED BOX FILLING")

    selected, total_weight, total_value, dp = knapsack(
        sorted_parcels,
        BOX_CAPACITY
    )

    print("\nSelected parcels:")

    for p in selected:
        print(
            p["id"],
            "| Weight:", p["weight"],
            "| Value:", p["value"],
            "| Destination:", p["destination"]
        )

    print("\nTotal selected weight:", total_weight, "kg")
    print("Total parcel value:", total_value)

    print("\nKnapsack DP Table:")

    for row in dp:
        print(row)

    # PHASE 4: GRAPH AND SHORTEST PATH
    print("\nPHASE 4: GRAPH PROCESSING AND ROUTE PLANNING")

    print("\nShortest paths from Depot:")

    distances, previous = dijkstra(graph, START_LOCATION)

    for location, distance in distances.items():
        print(f"{location}: {distance} km")

    destinations = list(dict.fromkeys(
        p["destination"] for p in selected
    ))

    print("\nSelected delivery locations:", destinations)

    if destinations:
        route, full_path, total_distance = nearest_neighbor(
            graph,
            START_LOCATION,
            destinations
        )

        print("\nApproximate delivery order:")
        print(" -> ".join(route))

        print("\nActual graph path:")
        print(" -> ".join(full_path))

        print("\nTotal delivery distance:", total_distance, "km")
    else:
        print("No parcels selected for delivery.")

    # PHASE 5: PERFORMANCE TESTING
    print("\nPHASE 5: PERFORMANCE TESTING")

    random.seed(42)

    test_data = []

    locations = list(graph.keys())[1:]

    for i in range(300):
        test_data.append({
            "id": f"T{i + 1}",
            "weight": random.randint(1, 10),
            "value": random.randint(20, 200),
            "priority": random.randint(1, 5),
            "deadline": random.randint(1, 10),
            "destination": random.choice(locations)
        })

    results = performance_test(test_data, test_data)

    print("\nPerformance Comparison:")
    print("Input Size | Merge Sort Time | Knapsack Time")
    print("-" * 55)

    for result in results:
        print(
            f"{result['size']:<11}"
            f"{result['sort_time']:.8f} sec   "
            f"{result['dp_time']:.8f} sec"
        )

    print("\nAlgorithm Complexity:")
    print("Merge Sort: O(n log n)")
    print("0/1 Knapsack DP: O(n x W)")
    print("Dijkstra: O(V^2 + E)")
    print("Nearest Neighbor: Approximation for TSP")

    print("\n" + "=" * 65)
    print("       COURIER PLANNING COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()