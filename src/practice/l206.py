# 给单链表头节点 head，反转链表并返回新的头节点。
# 例：[1,2,3,4,5] → [5,4,3,2,1]；[1,2] → [2,1]；[] → []；[1] → [1]。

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

def reverse_list(head):
    # if not head or not head.next:                  # 递归版
    #     return head
    # new_head = reverse_list(head.next)
    # head.next.next = head
    # head.next = None
    # return new_head

    prev = None               # 双指针
    cur = head
    while cur:
        nxt = cur.next        # ① 先存下一个（不存就丢了）
        cur.next = prev       # ② 当前节点掉头，指向已反转段
        prev = cur            # ③ prev 前进
        cur = nxt             # ④ cur 前进
    return prev               # 新头 = 原来的尾

# 头插法/新建链表：遍历旧链表，每次把节点插到新链表头部——好想，但需要新建节点（O(n) 空间），不如双指针。
# 对比：双指针 O(n) 时间 / O(1) 空间 最优；递归 O(n)/O(n)（递归栈）。

# 三个指针分别是什么
# 指针	                指向	                                 初始
# prev	已经反转好的那一段的头（当前节点的「前一个」）	None（反转后的尾巴是 None）
# cur	           正在处理的节点	                             head
# nxt	  cur 的下一个（还没处理的）——只是先存起来	                —
# 所以不是「头指针/尾指针」——prev 和 cur 是在链上同步往前走的两个指针，nxt 是临时保存。

# 用 [1,2,3] 走一遍
# 初始：prev=None, cur=1（1→2→3）

# 轮	                          操作	                                  结果
# 1	              nxt=2；1.next=None；prev=1；cur=2	                None←1，待处理 2→3
# 2	                nxt=3；2.next=1；prev=2；cur=3	                  1←2，待处理 3
# 3	              nxt=None；3.next=2；prev=3；cur=None	                    2←3
# 结束时 cur=None（走完了），prev=3 —— 它就是反转后的新头（原来的尾）。

print(to_list(reverse_list(make_list([1,2,3,4,5]))))
print(to_list(reverse_list(make_list([1,2]))))
print(to_list(reverse_list(make_list([]))))
print(to_list(reverse_list(make_list([1]))))