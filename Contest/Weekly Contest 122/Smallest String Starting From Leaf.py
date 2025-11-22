from collections import deque

class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        Queue = deque([(root, chr(ord('a') + root.val))])
        Ans = []

        while Queue:
            node, s = Queue.popleft()

            # Leaf
            if not node.left and not node.right:
                Ans.append(s)

            # Push children
            if node.left:
                new_s = chr(ord('a') + node.left.val) + s
                Queue.append((node.left, new_s))

            if node.right:
                new_s = chr(ord('a') + node.right.val) + s
                Queue.append((node.right, new_s))

        Ans.sort()
        return Ans[0]
