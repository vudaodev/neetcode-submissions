# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
index 0 in pre-order is the root node -> value of 1
find 1 in the in-order list
    everything to the left is on left half
    everything to the right is on right half

things in in-order should be O(1) look up -> use a hashmap

'''
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        #hm where key = node number, value = index within in-order -> allows us to quickly look up position of a node
        hm = {}
        for i,v in enumerate(inorder):
            hm[v] = i
        self.pre_idx = 0
        
        def helper(l,r):
            '''l,r for in-order range'''
            # base case: return if l > r
            if l > r:
                return None
            val = preorder[self.pre_idx]
            self.pre_idx += 1
            mid = hm[val]
            # assign current node
            node = TreeNode(val)    
            # recursively call left and right 
            node.left = helper(l,mid-1)
            node.right = helper(mid+1,r)
            return node

        return helper(0,len(inorder)-1)
