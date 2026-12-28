from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q=deque(students)
        c=0
        i=0
        while q and c<len(q):
            if q[0]==sandwiches[i]:
                q.popleft()
                i+=1
                c=0
            else:
                x=q.popleft()
                q.append(x)
                c+=1
        return len(q)