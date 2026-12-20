# 给你一棵二叉树的根节点 root，翻转这棵二叉树（每个节点的左右孩子交换），返回翻转后的根节点。
# 输入 [4,2,7,1,3,6,9]      输出 [4,7,2,9,6,3,1]
#         4                        4
#        / \                      / \
#       2   7     翻转 →         7   2
#      / \ / \                  / \ / \
#     1  3 6  9                9  6 3  1

from collections import deque              # 「从 collections 模块里把 deque 这个名字导进来」, # ① 导入双端队列
# collections 是什么
# Python 标准库里装「容器类」的模块（自带，不用 pip 装）。里面有：
# deque：双端队列（今天用）
# Counter：计数器（D26 做 169/202 时用过 from collections import Counter）
# defaultdict、OrderedDict……

# deque 是什么
# double-ended queue = 双端队列：两头都能 O(1) 进出：
# from collections import deque

# q = deque([1, 2, 3])
# q.append(4)        # 右边进 → [1,2,3,4]
# q.appendleft(0)    # 左边进 → [0,1,2,3,4]
# q.popleft()        # 左边出 → 0
# q.pop()            # 右边出 → 4

# 为什么建树要用它，不用 list
# 操作	                          list	                      deque
# 末尾 append / pop	              O(1)	                      O(1)
# 开头 pop(0)	             O(n)（后面全往前挪）	       O(1)（popleft()）
# 建树/层序遍历要反复「取队首」，用 list.pop(0) 数据一多就慢；deque.popleft() 是常数时间。数据小的时候两者结果一样，但习惯上队列就用 deque。

# 一句话：collections.deque = 双端队列；append 进右边、popleft 出左边 = 队列（先进先出），正好配 BFS 的「一层一层」顺序。

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 建树的思路：把层序数组「串」成节点
# 层序数组 [4,2,7,1,3,6,9] 的含义是：按层从左到右填，None 表示"这个位置没有孩子"。
def build_tree(arr):                   # ② 输入：层序数组
    if not arr:                        # ③ 空数组
        return None
    root = TreeNode(arr[0])            # ④ 第 1 个值是根
    queue = deque([root])              # ⑤ 队列 = 还等着配孩子的节点
    i = 1                              # ⑥ 数组指针：0 号已用，从 1 开始
    while queue and i < len(arr):      # ⑦ 队列非空 且 数组还有数
        node = queue.popleft()         # ⑧ 取出队首：轮到它配孩子
        if i < len(arr) and arr[i] is not None:   # ⑨ 还有数，且不是 None
            node.left = TreeNode(arr[i])          # ⑩ 建左孩子，挂到 node.left
            queue.append(node.left)               # ⑪ 左孩子进队（它以后也要配孩子）
        i += 1                                     # ⑫ 不管建没建（None 也算占位），指针后移
        if i < len(arr) and arr[i] is not None:   # ⑬ 右孩子，同理
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    return root                        # ⑭ 返回根，树建好了

# 逐个「为什么」
# ④ TreeNode(arr[0]) —— 层序的第一个数永远是根。

# ⑤ queue = deque([root]) —— 队列里放的是「已经建出来、但还没配孩子」的节点。一开始只有根。

# ⑧ node = queue.popleft() —— 取最早在等的那个（先进先出）。它配完左、右孩子就出队；它的孩子会进队，等下一轮。

# ⑨ if i < len(arr) and arr[i] is not None —— 两层判断：

# i < len(arr)：防数组越界
# arr[i] is not None：None 表示这个位置「没有孩子」，占位但不建节点
# ⑪ queue.append(node.left) —— 关键一步！如果不进队，那左孩子永远没机会配它自己的孩子（下一层就建不出来）。

# ⑫ i += 1 放在 if 外面 —— 因为 None 也占数组里的位置（[2, None, 3] 里第 2 个位置是 None，要跳过），指针必须走一格，不能因为没建节点就原地不动。

# ⑦ 两个条件缺一不可：queue 空了 → 所有已建节点都配完了（比如 [1] 这种，根没孩子）；i 到头了 → 数组没数可取了。

def invert_tree(root):
    # if not root:                    # 迭代 · 栈（DFS，模拟前序）
    #     return None
    # stack = [root]
    # while stack:
    #     node = stack.pop()
    #     node.left, node.right = node.right, node.left
    #     if node.left:  stack.append(node.left)
    #     if node.right: stack.append(node.right)
    # return root

    # if not root:                          # 队列一层层来（BFS）
    #     return None
    # q = deque([root])
    # while q:
    #     node = q.popleft()
    #     node.left, node.right = node.right, node.left   # 交换
    #     if node.left:  
    #         q.append(node.left)
    #     if node.right: 
    #         q.append(node.right)
    # return root

    # if not root:                                     # 先递归，再交换（后序）
    #     return None
    # invert_tree(root.left)                           # 先翻左子树
    # invert_tree(root.right)                          # 再翻右子树
    # root.left, root.right = root.right, root.left    # 最后换这一层
    # return root

    # if not root:                                     # 中序
    #     return None
    # invert_tree(root.left)                           # 原左
    # root.left, root.right = root.right, root.left    # 交换
    # invert_tree(root.left)                           # 交换后 root.left 是原右
    # return root

    if not root:                                     # 先交换，再递归（前序）
        return None
    root.left, root.right = root.right, root.left    # 先换这一层
    invert_tree(root.left)                           # 再翻左子树
    invert_tree(root.right)                          # 再翻右子树
    return root

# 将树转化为数组
def level_order(root):
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:        # 空位：记 None，不再展开
            res.append(None)
            continue
        res.append(node.val)    # 非空：记值
        q.append(node.left)     # 左右孩子都入队（哪怕是 None）
        q.append(node.right)
    while res and res[-1] is None:   # 去掉末尾连续的 None
        res.pop()
    return res
# 三个要点：

# 入队时不管左右孩子是不是 None 都入队——None 也是要记录的「空位」
# 遇到 None：记 None 后 continue（不展开，否则会无限入队）
# 最后 while res[-1] is None: pop 去尾部 None（[1, None, 2] 中间的 None 保留）

print(level_order(invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))))       # [4, 7, 2, 9, 6, 3, 1]
print(level_order(invert_tree(build_tree([2, 1, 3]))))                   # [2, 3, 1]
print(level_order(invert_tree(build_tree([]))))                          # []
print(level_order(invert_tree(build_tree([1, 2]))))                      # [1, None, 2]