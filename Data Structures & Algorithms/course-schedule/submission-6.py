class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacency = {i:[] for i in range(numCourses)}
        for course, prerequisite in prerequisites:
            adjacency[course].append(prerequisite)

        # For cycle detection
        visited = set()
        def dfs(node):
            if node in visited:
                return False

            if adjacency[node] is None:
                return True

            visited.add(node)
            for j in adjacency[node]:
                if not dfs(j): return False
            
            visited.remove(node)
            adjacency[node] = [
                
            ]
            return True


        for course in adjacency:
            if not dfs(course): return False
        return True