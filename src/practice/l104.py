# 给 root，返回最大深度（根到最远叶子节点的节点数）。 例：[3,9,20,null,null,15,7] → 3；[1,null,2] → 2； []→ 0。 提示：递归 1 + max(左子树深度, 右子树深度)；空树返回 0。你写 226 时建的 build_tree/level_order 可以直接拿来用。


from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    def __repr__(self):
        return f"TreeNode({self.val})"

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

def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
# 树的深度 = 根自己（1 层）+ 左右子树里更深的那棵的深度。

# 注意是用 max 取较大值，不能用 + 把两边相加——深度看的是“最远的那条路”，不是所有节点。写成 1 + 左 + 右 就变成“总节点数”了。

# 拿 [3, 9, 20, None, None, 15, 7] 展开：

# 代码块


# max_depth(3) = 1 + max( max_depth(9), max_depth(20) )
#              = 1 + max( 1 + max(0,0),  1 + max( max_depth(15), max_depth(7) ) )
#              = 1 + max( 1,              1 + max(1, 1) )
#              = 1 + max( 1, 2 )
#              = 3
# max_depth(9)：9 无孩子 → 1 + max(0,0) = 1
# max_depth(20)：20 有 15、7 两个叶子 → 1 + max(1,1) = 2
# 根 3：1 + max(1,2) = 3
# if root is None: return 0 是递归出口——走到空节点就返回 0，否则永远递归下去。

# print(max_depth(build_tree([3,9,20,None,None,15,7])))
# print(max_depth(build_tree([1,None,2])))
# print(max_depth(build_tree([])))
# print(build_tree([3,9,20,None,None,15,7]))
print(max_depth(build_tree([3, 9, 20, None, None, 15, 7])))  # 3
print(max_depth(build_tree([1, None, 2])))                   # 2
print(max_depth(build_tree([])))                              # 0
print(max_depth(build_tree([1])))                             # 1