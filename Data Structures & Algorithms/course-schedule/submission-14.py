# This is using Kahn's algorithm

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Keep track of prereq-to-courses dict, and indegrees (num prereqs) per course
        prereq_to_courses: dict[int, set] = defaultdict(set)  # prereq => courses
        indegrees = defaultdict(int)

        for entry in prerequisites:
            prereq, course = entry
            prereq_to_courses[prereq].add(course)
            indegrees[course] += 1

        # for i in range(numCourses):
        #     print(f"course {i} has indegrees={indegrees[i]} deps={prereq_to_courses[i]}")

        # Build a queue of courses that have no initial prereqs
        queue = deque()
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)

        # Keep taking courses (from the queue) and for all of their dependent
        # courses, decrement indegrees. If indegrees==0, then all prereqs for 
        # that other queue are met, so it can be taken, thus add it to the queue.
        finished = 0
        while queue:
            course = queue.popleft()
            finished += 1

            deps = prereq_to_courses[course]
            for d in deps:
                indegrees[d] -= 1
                if indegrees[d] == 0:
                    queue.append(d)
        
        # Return success if we finished all courses
        return finished == numCourses