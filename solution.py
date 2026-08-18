"""
Problem:
Course Schedule II

Difficulty:
Medium

Pattern:
Graph + Topological Sort

Approach:
Kahn's Algorithm using BFS

Time Complexity:
O(V + E)

Space Complexity:
O(V + E)
"""

from collections import deque


class Solution:

    def findOrder(self, numCourses, prerequisites):

        graph = [[] for _ in range(numCourses)]

        indegree = [0] * numCourses

        for course, prerequisite in prerequisites:

            graph[prerequisite].append(course)

            indegree[course] += 1

        queue = deque()

        for course in range(numCourses):

            if indegree[course] == 0:
                queue.append(course)

        order = []

        while queue:

            course = queue.popleft()

            order.append(course)

            for next_course in graph[course]:

                indegree[next_course] -= 1

                if indegree[next_course] == 0:
                    queue.append(next_course)

        if len(order) == numCourses:
            return order

        return []


if __name__ == "__main__":

    numCourses = 2

    prerequisites = [[1, 0]]

    solution = Solution()

    print(solution.findOrder(numCourses, prerequisites))
