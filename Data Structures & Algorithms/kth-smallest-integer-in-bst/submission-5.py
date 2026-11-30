# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []

        if not root:
            return
        
        # queue = collections.deque([root])

        # while queue:
        #     for i in range(len(queue)):
        #         node = queue.popleft()
        #         res.append(node.val)

        #         if node.left:
        #             queue.append(node.left)
                
        #         if node.right:
        #             queue.append(node.right)
        
        # res.sort()

        stack = [(root, 0)]

        while stack:
            node, length = stack.pop()

            res.append(node.val)

            if node.right:
                stack.append([node.right, length+1])
                
            if node.left:
                stack.append([node.left, length+1])
                
        res.sort()
        return res[k-1]