from collections import deque

class Solution:
    def hasPathSum(self, root, targetSum):
        if not root:
            return False

        q = deque([(root, root.val)])

        while q:
            node, total = q.popleft()

            if not node.left and not node.right:
                if total == targetSum:
                    return True

            if node.left:
                q.append((node.left, total + node.left.val))

            if node.right:
                q.append((node.right, total + node.right.val))

        return False