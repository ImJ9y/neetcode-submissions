class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = [i for i in range(n)]
        ranks = [1] * n

        def find(n):
            res = n
            while res != parents[res]:
                parents[res] = parents[parents[res]]
                res = parents[res]
            
            return res
        

        def union(n1, n2):
            u1, u2 = find(n1), find(n2)

            if u1 == u2:
                return 0
            
            if u1 < u2:
                parents[u1] = u2
                ranks[u2] += ranks[u1]
            else:
                parents[u2] = u1
                ranks[u1] += ranks[u2]
            
            return 1
        
        res = n
        for n1, n2 in edges:
            res -= union(n1,n2)
        
        return res
