class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}
        res =[]

        for num in nums:
            count_map[num] = 1 + count_map.get(num, 0)
        
        count_map = sorted(count_map.items(), key = lambda item:item[1], reverse = True)
        
        for num, val in count_map:
            if k > 0:
                k -= 1
                res.append(num)
        
        return res