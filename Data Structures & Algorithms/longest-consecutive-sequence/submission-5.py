class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest, count = 0, 1
        nums.sort()
        first_num = float('-inf')
        
        for num in nums:
            if first_num < num:
                if first_num+1 == num:
                    count += 1
                else:
                    count = 1
                first_num = num
            
            longest = max(longest, count)
        return longest