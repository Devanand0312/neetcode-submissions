class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build edges from prerequisite to dependent course.
        graph = [[] for _ in range(numCourses)]
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)

        # Track courses as unvisited (0), visiting (1), or completed (2).
        state = [0] * numCourses

        # A back edge to a visiting course means there is a cycle.
        def has_cycle(course: int) -> bool:
            if state[course] == 1:
                return True
            if state[course] == 2:
                return False

            state[course] = 1
            for next_course in graph[course]:
                if has_cycle(next_course):
                    return True
            state[course] = 2
            return False

        # Check every component, including courses with no prerequisites.
        for course in range(numCourses):
            if state[course] == 0 and has_cycle(course):
                return False
        return True