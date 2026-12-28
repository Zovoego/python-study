# 给一棵二叉树的根 root，返回它的中序遍历（顺序：左 → 根 → 右）。 例：[1,null,2,3] →
#     1
#      \
#       2
#      /
#     3
# 中序：[1, 3, 2]；空树 → []。

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(arr):
    if not arr:
        return None
    root = TreeNode(arr[0])
    queue = deque([root])
    i = 1
    while queue and i < len(arr):
        node = queue.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root

def inorder(root):
    res = []                     # 迭代（栈）
    stack = []
    cur = root
    while cur or stack:          # 还有没走完的节点
        while cur:               # 一路向左，压栈
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()        # 弹出栈顶 = 当前最左的节点
        res.append(cur.val)      # 访问它
        cur = cur.right          # 转向它的右子树（下一轮继续）
    return res

    # if not root:               # 递归法
    #     return []
    # return inorder(root.left) + [root.val] + inorder(root.right)

print(inorder(build_tree([1, None, 2, 3])))      # [1, 3, 2]
print(inorder(build_tree([1, None, 2])))         # [1, 2]
print(inorder(build_tree([])))                   # []
print(inorder(build_tree([4, 2, 7, 1, 3, 6, 9])))  # [1, 2, 3, 4, 6, 7, 9]