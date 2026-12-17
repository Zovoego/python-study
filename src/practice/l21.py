# 给两个升序链表 l1、l2，把它们合并成一个升序链表并返回头节点。
# l1: 1 → 2 → 4
# l2: 1 → 3 → 4
# 合并: 1 → 1 → 2 → 3 → 4 → 4
# l1: None, l2: None  → None
# l1: 1 → 3, l2: 2    → 1 → 2 → 3

# cur = head              # 遍历模板
# while cur:              # cur 为 None 就到底了
#     print(cur.val)
#     cur = cur.next      # 往后走一步

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # 值
        self.next = next    # 指向下一个节点（None = 结束）

def make_list(nums):              # 数组变链表
    dummy = ListNode()            # 哑节点：不存数，只当"起点"
    tail = dummy                  # tail = 当前最后一节
    for x in nums:
        tail.next = ListNode(x)   # 新车厢挂到尾巴后面
        tail = tail.next          # 尾巴往前挪一节
    return dummy.next             # 哑节点后面那节 = 真正的头

def to_list(head):                # 链表变数组
    res = []
    cur = head
    while cur:
        res.append(cur.val)
        cur = cur.next
    return res

def merge_two_sorted_lists(l1, l2):           # 迭代版
    dummy = ListNode()            # 哑节点：结果的头藏在这里
    tail = dummy                  # tail = 结果链表当前最后一节
    cur1, cur2 = l1, l2           # 两个指针，各走各的
    while cur1 and cur2:          # 两边都还有节点时，比较
        if cur1.val <= cur2.val:
            tail.next = cur1      # 谁小，谁先接上
            cur1 = cur1.next      # 被接走的那个往后走
        else:
            tail.next = cur2
            cur2 = cur2.next
        tail = tail.next          # 尾巴挪到新接的节点
    # 循环结束时：至少一边走完了，另一边剩下的整串直接接上
    tail.next = cur1 if cur1 else cur2
    return dummy.next          # 不用 dummy 的话，你得特判「第一个节点选 l1 还是 l2」「空链表怎么办」；有了它，所有节点都走同一套循环，最后 return dummy.next 就行——把特判变成统一逻辑（这就是「哨兵节点」的经典用法）

# print(to_list(make_list([1, 2, 4])))
print(to_list(merge_two_sorted_lists(make_list([1, 2, 4]), make_list([1, 3, 4]))))   # [1, 1, 2, 3, 4, 4]
print(to_list(merge_two_sorted_lists(make_list([]), make_list([]))))                  # []
print(to_list(merge_two_sorted_lists(make_list([]), make_list([0]))))                 # [0]
print(to_list(merge_two_sorted_lists(make_list([1, 3]), make_list([2]))))             # [1, 2, 3]

def merge_two_lists(l1, l2):            # 递归版
    if not l1:
        return l2            # 出口 1：l1 空了，剩下整串 l2 就是结果
    if not l2:
        return l1            # 出口 2：l2 空了，剩下整串 l1 就是结果
    if l1.val <= l2.val:
        l1.next = merge_two_lists(l1.next, l2)   # 当前头的 next = 剩下两串的合并结果
        return l1                                 # 当前头就是结果的头
    else:
        l2.next = merge_two_lists(l1, l2.next)
        return l2

# 出口：只要一条链空了，另一条剩下的整串就是答案（和迭代版里 tail.next = cur1 if cur1 else cur2 是同一个意思）
# 信任子问题：merge_two_lists(l1.next, l2) 负责把「l1 除头之后的链」和「l2」合好，返回新链的头
# 当前层：谁的头小，谁就当结果的头；它的 next 指向子问题返回的头
# merge(1→2→4, 1→3→4):
#   1 <= 1 → l1(1) 当头；l1.next = merge(2→4, 1→3→4)
#     merge(2→4, 1→3→4):
#       2 > 1 → l2(1) 当头；l2.next = merge(2→4, 3→4)
#         merge(2→4, 3→4):
#           2 <= 3 → l1(2) 当头；l1.next = merge(4, 3→4)
#             merge(4, 3→4):
#               4 > 3 → l2(3) 当头；l2.next = merge(4, 4)
#                 merge(4, 4):
#                   4 <= 4 → l1(4) 当头；l1.next = merge(None, 4)
#                     merge(None, 4) → 出口 return 4
#                   → 返回 4→4
#                 → 返回 3→4→4
#               → 返回 2→3→4→4
#             → 返回 1→2→3→4→4
#           → 返回 1→1→2→3→4→4   ✔
# 注意：递归版里不需要 dummy 和 tail——因为「结果的头」就是每层 return 的那个节点，next 直接连上，不用手工维护尾巴。
# 时间 O(m+n)，空间 O(m+n)（每层递归占一个栈帧）
# 链表很长时 Python 会 RecursionError（默认约 1000 层）——所以实际工程更爱迭代版

print(to_list(merge_two_lists(make_list([1, 2, 4]), make_list([1, 3, 4]))))   # [1, 1, 2, 3, 4, 4]
print(to_list(merge_two_lists(make_list([]), make_list([]))))                  # []
print(to_list(merge_two_lists(make_list([]), make_list([0]))))                 # [0]
print(to_list(merge_two_lists(make_list([1, 3]), make_list([2]))))             # [1, 2, 3]