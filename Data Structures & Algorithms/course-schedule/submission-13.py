class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Data structures
        prereq_to_courses: dict[int, set] = defaultdict(set)  # prereq => courses
        indegrees = defaultdict(int)

        for entry in prerequisites:
            prereq, course = entry
            prereq_to_courses[prereq].add(course)
            indegrees[course] += 1

        # for i in range(numCourses):
        #     print(f"course {i} has indegrees={indegrees[i]} deps={prereq_to_courses[i]}")

        queue = deque()
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)

        finished = 0
        while queue:
            course = queue.popleft()
            finished += 1

            deps = prereq_to_courses[course]
            for d in deps:
                indegrees[d] -= 1
                if indegrees[d] == 0:
                    queue.append(d)
        
        return finished == numCourses