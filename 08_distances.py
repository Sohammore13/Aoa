import math


def euclidean_distance(p, q):
    if len(p) != len(q):
        raise ValueError(f"Dimension mismatch: {len(p)}D vs {len(q)}D")
    squared_sum = sum((pi - qi) ** 2 for pi, qi in zip(p, q))
    return math.sqrt(squared_sum)


def euclidean_distance_matrix(points):
    n = len(points)
    matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d = euclidean_distance(points[i], points[j])
            matrix[i][j] = d
            matrix[j][i] = d
    return matrix


def jaccard_similarity(A, B):
    set_a = set(A)
    set_b = set(B)
    intersection = set_a & set_b
    union = set_a | set_b
    if not union:
        return 1.0
    return len(intersection) / len(union)


def jaccard_distance(A, B):
    return 1.0 - jaccard_similarity(A, B)


def jaccard_for_strings(s1, s2, ngram=1):
    def get_ngrams(s, n):
        return set(s[i:i+n] for i in range(len(s) - n + 1))
    ngrams1 = get_ngrams(s1, ngram)
    ngrams2 = get_ngrams(s2, ngram)
    return jaccard_distance(ngrams1, ngrams2)


if __name__ == "__main__":
    print("=" * 60)
    print("           EUCLIDEAN DISTANCE")
    print("=" * 60)

    p1, q1 = (1, 2), (4, 6)
    d1 = euclidean_distance(p1, q1)
    print(f"\n2D: Point A = {p1}, Point B = {q1}")
    print(f"    Euclidean Distance = {d1:.4f}")

    p2, q2 = (1, 2, 3), (4, 5, 6)
    d2 = euclidean_distance(p2, q2)
    print(f"\n3D: Point A = {p2}, Point B = {q2}")
    print(f"    Euclidean Distance = {d2:.4f}")

    p3 = [1, 0, 1, 0, 1]
    q3 = [0, 1, 0, 1, 0]
    d3 = euclidean_distance(p3, q3)
    print(f"\n5D: Point A = {p3}")
    print(f"    Point B = {q3}")
    print(f"    Euclidean Distance = {d3:.4f}")

    points = [[1, 2], [3, 4], [5, 6], [7, 8]]
    dist_matrix = euclidean_distance_matrix(points)

    print(f"\nPairwise Euclidean Distance Matrix for {points}:")
    print(f"{'':>5}" + "".join(f"P{j:<7}" for j in range(len(points))))
    for i, row in enumerate(dist_matrix):
        print(f"P{i:<4}" + "".join(f"{val:<8.4f}" for val in row))

    print("\n" + "=" * 60)
    print("           JACCARD DISTANCE")
    print("=" * 60)

    A1 = {1, 2, 3, 4, 5}
    B1 = {3, 4, 5, 6, 7}
    sim1 = jaccard_similarity(A1, B1)
    dist1 = jaccard_distance(A1, B1)

    print(f"\nSet A = {A1}")
    print(f"Set B = {B1}")
    print(f"Intersection A & B = {A1 & B1}  (size = {len(A1 & B1)})")
    print(f"Union A | B = {A1 | B1}  (size = {len(A1 | B1)})")
    print(f"Jaccard Similarity = {len(A1 & B1)}/{len(A1 | B1)} = {sim1:.4f}")
    print(f"Jaccard Distance   = 1 - {sim1:.4f} = {dist1:.4f}")

    doc1 = set("the quick brown fox".split())
    doc2 = set("the lazy brown dog".split())
    sim2 = jaccard_similarity(doc1, doc2)
    dist2 = jaccard_distance(doc1, doc2)

    print(f"\nDocument 1 words: {doc1}")
    print(f"Document 2 words: {doc2}")
    print(f"Jaccard Similarity = {sim2:.4f}")
    print(f"Jaccard Distance   = {dist2:.4f}")

    s1 = "night"
    s2 = "nacht"
    char_dist = jaccard_for_strings(s1, s2, ngram=2)
    print(f"\nString '{s1}' vs '{s2}' (bigram Jaccard Distance): {char_dist:.4f}")

    print(f"\nIdentical sets {{1,2,3}} vs {{1,2,3}}: Jaccard Dist = {jaccard_distance({1,2,3},{1,2,3}):.4f}")
    print(f"Disjoint sets  {{1,2,3}} vs {{4,5,6}}: Jaccard Dist = {jaccard_distance({1,2,3},{4,5,6}):.4f}")
