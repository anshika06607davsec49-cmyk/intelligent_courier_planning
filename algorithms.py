import time


# 1. MERGE SORT
def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        key_left = (-left[i]["priority"], left[i]["deadline"])
        key_right = (-right[j]["priority"], right[j]["deadline"])

        if key_left <= key_right:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# 2. 0/1 KNAPSACK - DYNAMIC PROGRAMMING
def knapsack(parcels, capacity):
    n = len(parcels)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    total_weight = sum(p["weight"] for p in selected)
    total_value = sum(p["value"] for p in selected)

    return selected, total_weight, total_value, dp


# 3. DIJKSTRA'S SHORTEST PATH ALGORITHM
def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    unvisited = set(graph.keys())

    while unvisited:
        current = min(
            unvisited,
            key=lambda node: distances[node]
        )

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        for neighbor, weight in graph[current].items():
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    return distances, previous


def get_path(previous, start, end):
    path = []
    current = end

    while current is not None:
        path.append(current)

        if current == start:
            break

        current = previous[current]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path


# 4. NEAREST NEIGHBOR - TSP APPROXIMATION
def nearest_neighbor(graph, start, destinations):
    unvisited = set(destinations)
    current = start

    route = [start]
    full_path = [start]
    total_distance = 0

    while unvisited:
        distances, previous = dijkstra(graph, current)

        reachable = [
            node for node in unvisited
            if distances[node] != float("inf")
        ]

        if not reachable:
            break

        next_node = min(
            reachable,
            key=lambda node: distances[node]
        )

        distance = distances[next_node]
        path = get_path(previous, current, next_node)

        total_distance += distance
        full_path.extend(path[1:])

        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    # Return to the starting depot
    if current != start and not unvisited:
        distances, previous = dijkstra(graph, current)

        if distances[start] != float("inf"):
            distance = distances[start]
            path = get_path(previous, current, start)

            total_distance += distance
            full_path.extend(path[1:])
            route.append(start)

    return route, full_path, total_distance


# 5. PERFORMANCE TESTING
def performance_test(sort_data, test_parcels):
    results = []

    for size in [20, 100, 300]:
        data = sort_data[:size]

        start_time = time.perf_counter()
        merge_sort(data)
        sort_time = time.perf_counter() - start_time

        capacity = max(50, size * 2)

        start_time = time.perf_counter()
        knapsack(test_parcels[:size], capacity)
        dp_time = time.perf_counter() - start_time

        results.append({
            "size": size,
            "sort_time": sort_time,
            "dp_time": dp_time
        })

    return results