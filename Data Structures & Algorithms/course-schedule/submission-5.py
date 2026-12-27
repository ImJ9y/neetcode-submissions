class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preq_map = {i:[] for i in range(numCourses)}

        for cur, preq in prerequisites:
            preq_map[cur].append(preq)
        
        visit, cycle = set(), set()
        res = []

        def dfs(cur):
            if cur in visit:
                return True
            if cur in cycle:
                return False
            
            cycle.add(cur)
            for preq in preq_map[cur]:
                if not dfs(preq):
                    return False
            cycle.remove(cur)
            res.append(cur)
            visit.add(cur)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
            
        return True if res else False
