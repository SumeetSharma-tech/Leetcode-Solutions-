class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        col_map = defaultdict(list)      # column → list of (row, value)
        Queue = deque([(root, 0, 0)])    # node, row, col

        while Queue:
            node, row, col = Queue.popleft()

            col_map[col].append((row, node.val))

            if node.left:
                Queue.append((node.left, row + 1, col - 1))

            if node.right:
                Queue.append((node.right, row + 1, col + 1))

        # Sort columns by key
        result = []

        for col in sorted(col_map.keys()):
            # sort by: row first, then node value
            col_map[col].sort()
            result.append([val for _, val in col_map[col]])

        return result
