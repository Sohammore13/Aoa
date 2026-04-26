class SumOfSubsets:
    def __init__(self, numbers, target):
        self.numbers = sorted(numbers)
        self.target = target
        self.n = len(numbers)
        self.solutions = []
        self.calls = 0

    def solve(self):
        self.solutions = []
        self.calls = 0
        self._backtrack(0, [], 0)
        return self.solutions

    def _backtrack(self, index, current_subset, current_sum):
        self.calls += 1

        if current_sum == self.target:
            self.solutions.append(list(current_subset))
            print(f"  [FOUND] {current_subset}  (sum = {self.target})")
            return

        for i in range(index, self.n):
            num = self.numbers[i]

            if current_sum + num > self.target:
                print(f"  [PRUNE] {current_subset + [num]} (sum {current_sum + num} > {self.target})")
                break

            current_subset.append(num)
            self._backtrack(i + 1, current_subset, current_sum + num)
            current_subset.pop()


class GraphColoring:
    def __init__(self, num_vertices, adj_matrix, num_colors):
        self.V = num_vertices
        self.graph = adj_matrix
        self.m = num_colors
        self.color = [0] * num_vertices
        self.solutions = []
        self.calls = 0

    def is_safe(self, vertex, color):
        for neighbour in range(self.V):
            if self.graph[vertex][neighbour] == 1 and self.color[neighbour] == color:
                return False
        return True

    def solve(self, find_all=False):
        self.solutions = []
        self.calls = 0
        result = self._backtrack(0, find_all)
        return result

    def _backtrack(self, vertex, find_all=False):
        self.calls += 1

        if vertex == self.V:
            self.solutions.append(list(self.color))
            color_names = ['', 'Red', 'Green', 'Blue', 'Yellow', 'Purple', 'Orange']
            coloring = {v: color_names[self.color[v]] if self.color[v] <= len(color_names)-1
                        else f"Color{self.color[v]}" for v in range(self.V)}
            print(f"  [SOLUTION] {self.color}")
            print(f"    Vertex colors : {coloring}")
            return True

        found = False

        for c in range(1, self.m + 1):
            if self.is_safe(vertex, c):
                self.color[vertex] = c
                print(f"  -> Vertex {vertex} = Color {c}")

                if self._backtrack(vertex + 1, find_all):
                    found = True
                    if not find_all:
                        return True

                self.color[vertex] = 0
                print(f"  <- Backtrack from Vertex {vertex}")

        return found

    def chromatic_number(self):
        for m in range(1, self.V + 1):
            self.m = m
            self.color = [0] * self.V
            self.solutions = []
            if self.solve(find_all=False):
                return m
        return self.V


if __name__ == "__main__":
    print("=" * 60)
    print("          SUM OF SUBSETS (Backtracking)")
    print("=" * 60)

    numbers1 = [3, 1, 4, 2, 2]
    target1 = 6
    print(f"\nSet    : {numbers1}")
    print(f"Target : {target1}")
    print(f"\nBacktracking trace:")
    sos1 = SumOfSubsets(numbers1, target1)
    solutions1 = sos1.solve()
    print(f"\nAll subsets summing to {target1} : {solutions1}")
    print(f"Total backtracking calls         : {sos1.calls}")

    print("\n" + "-" * 60)

    numbers2 = [10, 7, 5, 18, 12, 20, 15]
    target2 = 35
    print(f"\nSet    : {numbers2}")
    print(f"Target : {target2}")
    print(f"\nBacktracking trace:")
    sos2 = SumOfSubsets(numbers2, target2)
    solutions2 = sos2.solve()
    print(f"\nAll subsets summing to {target2} : {solutions2}")
    print(f"Total backtracking calls         : {sos2.calls}")

    print("\n" + "=" * 60)
    print("          GRAPH COLORING (Backtracking)")
    print("=" * 60)

    V1 = 4
    adj1 = [
        [0, 1, 1, 1],
        [1, 0, 1, 0],
        [1, 1, 0, 1],
        [1, 0, 1, 0],
    ]
    m1 = 3

    print(f"\nGraph: {V1} vertices, Adjacency Matrix:")
    for row in adj1:
        print(f"  {row}")
    print(f"\nAttempting {m1}-coloring...")
    print(f"\nBacktracking trace:")

    gc1 = GraphColoring(V1, adj1, m1)
    found1 = gc1.solve(find_all=False)

    print(f"\nResult: {'Coloring found!' if found1 else 'No valid coloring.'}")
    print(f"Backtracking calls: {gc1.calls}")

    gc1_chromatic = GraphColoring(V1, adj1, m1)
    chromatic = gc1_chromatic.chromatic_number()
    print(f"Chromatic Number of this graph: {chromatic}")

    print("\n" + "-" * 60)

    V2 = 5
    adj2 = [
        [0, 1, 0, 0, 1],
        [1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 0, 1],
        [1, 0, 0, 1, 0],
    ]
    m2 = 3

    print(f"\nGraph: {V2} vertices (cycle C5), Adjacency Matrix:")
    for row in adj2:
        print(f"  {row}")
    print(f"\nFinding ALL valid {m2}-colorings:")
    print(f"\nBacktracking trace:")

    gc2 = GraphColoring(V2, adj2, m2)
    gc2.solve(find_all=True)

    print(f"\nTotal valid {m2}-colorings found: {len(gc2.solutions)}")
    print(f"Backtracking calls              : {gc2.calls}")
