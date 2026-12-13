class Solution:
    def calcEquation(self, equations, values, queries):
        graph = {}

        # Step 1: Build Graph
        for (a, b), value in zip(equations, values):
            if a not in graph:
                graph[a] = {}
            if b not in graph:
                graph[b] = {}

            graph[a][b] = value
            graph[b][a] = 1 / value

        # Step 2: DFS
        def dfs(start, end, visited):
            if start not in graph or end not in graph:
                return -1.0

            if start == end:
                return 1.0

            visited.add(start)

            for neighbor, weight in graph[start].items():
                if neighbor not in visited:
                    result = dfs(neighbor, end, visited)

                    if result != -1.0:
                        return weight * result

            return -1.0

        # Step 3: Process Queries
        answers = []

        for a, b in queries:
            answers.append(dfs(a, b, set()))

        return answers
