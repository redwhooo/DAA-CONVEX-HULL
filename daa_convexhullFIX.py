from typing import List, Tuple
Point = Tuple[int, int]

# DIVIDE & CONQUER
def convex_hull_dc(points: List[Point]) -> List[Point]:

    points = sorted(set(points))

    # base case
    if len(points) <= 5:
        return brute_hull(points)

    # divide
    mid = len(points) // 2
    left_points = points[:mid]
    right_points = points[mid:]

    # conquer
    left_hull = convex_hull_dc(left_points)
    right_hull = convex_hull_dc(right_points)

    # merge
    return build_hull(left_hull + right_hull)

# BASE CASE 
def brute_hull(points: List[Point]) -> List[Point]:
    if len(points) <= 1:
        return points

    hull = []
    n = len(points)

    for i in range(n):
        for j in range(n):
            if i == j:
                continue

            a, b = points[i], points[j]
            valid = True

            for k in range(n):
                if k == i or k == j:
                    continue
                if cross(a, b, points[k]) < 0:
                    valid = False
                    break

            if valid:
                hull.append(a)
                hull.append(b)

    return list(dict.fromkeys(hull))

# MERGE 
def build_hull(points: List[Point]) -> List[Point]:

    points = sorted(set(points))

    if len(points) <= 1:
        return points

    # lower hull
    lower = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # upper hull
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]

# GEOMETRY
def cross(o: Point, a: Point, b: Point) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

# MAIN ENTRY 
if __name__ == "__main__":
    points = [
        (81, 14), (3, 94), (35, 31), (28, 17), (94, 13),
        (86, 94), (69, 11), (75, 54), (4, 3), (11, 27),
        (29, 64), (77, 3), (71, 25), (91, 83), (89, 69)
    ]

    hull = convex_hull_dc(points)

    print("Hull:", hull)
    print("Jumlah titik hull:", len(hull))