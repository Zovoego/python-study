# 给两个单链表头节点 headA、headB，找出并返回它们相交的起始节点；如果不相交返回 None。
# 例：A = [4,1,8,4,5]、B = [5,6,1,8,4,5]，从值 8 那个节点起共用同一段尾巴（是同一个节点对象，不是值相等）。
# 提示：两个指针各走一条链，走到头就换到另一条链的开头继续走（p 走 A→B，q 走 B→A）——总路程一样，有交点必在交点相遇；没交点就同时到 None。另一个思路：先算长度差，长的先走差步。
# 构造测试（需要让两链表共享尾部）：
# python

# # 公共段：8 -> 4 -> 5
# common = make_list([8, 4, 5])
# # A: 4 -> 1 -> 8 -> 4 -> 5
# a = make_list([4, 1]); a.next.next = common
# # B: 5 -> 6 -> 1 -> 8 -> 4 -> 5
# b = make_list([5, 6, 1]); b.next.next.next = common

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def make_list(nums):
    dummy = ListNode()
    tail = dummy
    for x in nums:
        tail.next = ListNode(x)
        tail = tail.next
    return dummy.next

def to_list(head):
    res = []
    cur = head
    while cur:
        res.append(cur.val)
        cur = cur.next
    return res

def get_intersection_node(headA, headB):
    # seen = set()                # 哈希集合
    # p = headA
    # while p:
    #     seen.add(p)
    #     p = p.next
    # q = headB
    # while q:
    #     if q in seen:
    #         return q
    #     q = q.next
    # return None
# 思路：把 A 的每个节点对象存进集合（set 里存的是对象，按身份区分）→ 遍历 B，第一个「在集合里出现过」的节点就是交点。

    # lenA = lenB = 0                         # 先算长度差，长的先走
    # p = headA
    # while p:
    #     lenA += 1; p = p.next
    # p = headB
    # while p:
    #     lenB += 1; p = p.next

    # p, q = headA, headB
    # if lenA > lenB:
    #     for _ in range(lenA - lenB):
    #         p = p.next
    # else:
    #     for _ in range(lenB - lenA):
    #         q = q.next

    # while p is not q:
    #     p = p.next
    #     q = q.next
    # return p
    # 思路：两条链长度不同，先把长的「多出来那段」走掉 → 两个指针站到同一起跑线（离各自尾部距离相等）→ 同步走，第一个相同节点就是交点；都到 None 就是不相交。


    """返回 headA 与 headB 的相交起始节点；不相交返回 None。"""
    p, q = headA, headB                # 换头法
    while p is not q:                  # 走到同一个节点（或都为 None）就停
        p = p.next if p else headB     # p 到 None 就换到 B 的头
        q = q.next if q else headA     # q 到 None 就换到 A 的头
    return p                           # 相遇节点 / None


# common = make_list([8, 4, 5])
# # ① 相交：A=[4,1,8,4,5], B=[5,6,1,8,4,5]，交点在值 8 的节点
# a1 = make_list([4, 1]); a1.next.next = common
# b1 = make_list([5, 6, 1]); b1.next.next.next = common
# # ② 不相交：同样两串值，但节点各自独立
# a2 = make_list([4, 1, 8, 4, 5])
# b2 = make_list([5, 6, 1, 8, 4, 5])
# # ③ 相交在头：A 就是 common，B=[5,6,1]+common
# a3 = common
# b3 = make_list([5, 6, 1]); b3.next.next.next = common
# # ④ 值相等但不同节点：[1] 和 [1] —— 应返回 None
# node = get_intersection_node(a1, b1)
# print(node.val if node else None)      # → 8

#      #	                                                  构造	                                                                        预期
# ① 中间相交	              common = make_list([8,4,5])；a = [4,1] + common；b = [5,6,1] + common	                           返回 8 节点（is common 为 True）
# ② 不相交（值相同）	        a = make_list([4,1,8,4,5])；b = make_list([5,6,1,8,4,5])（各自独立）	                                       None
# ③ 相交在头	                           a = common；b = make_list([5,6,1]) + common	                                              返回 8（is common 为 True）
# ④ 单节点相交	                 common = make_list([1])；a = common；b = make_list([2]) + common	                                  返回 1（is common 为 True）
# ⑤ 一长一短不相交	                         a = make_list([1,2,3])；b = make_list([4,5])	                                                 None
# ⑥ 空链表	                                       a = None；b = make_list([1])	                                                            None

common = make_list([8, 4, 5])
a1 = make_list([4, 1]); a1.next.next = common
b1 = make_list([5, 6, 1]); b1.next.next.next = common
print(get_intersection_node(a1, b1).val)          # 8
print(get_intersection_node(a1, b1) is common)    # True  ← 是同一个节点

a2 = make_list([4, 1, 8, 4, 5])
b2 = make_list([5, 6, 1, 8, 4, 5])
print(get_intersection_node(a2, b2))              # None

a3 = common
b3 = make_list([5, 6, 1]); b3.next.next.next = common
print(get_intersection_node(a3, b3).val)          # 8

# 对比
# 写法	                         时间	                      空间	                    评价
# A 双指针换头（你写的）	      O(m+n)	                   O(1)	                最优、面试推荐
# B 长度差对齐	                 O(m+n)	                      O(1)	              思路直白，代码稍长
# C 哈希集合	                 O(m+n)	                      O(m)	               最好想，但费空间
# 一句话：A 和 B 都是 O(1) 空间；C 用空间换「好想」。面试时说「我用换头法，O(1) 空间；也可以用哈希集合但费 O(m)」——把三种都点出来是加分项。