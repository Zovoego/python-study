# 给链表头 head，判断链表中是否有环（某个节点沿 next 指针能再次走到）。 有环 → True，无环 → False。
# 用例：[3,2,0,-4]（尾接 index 1）→ True；[1,2]（尾接 index 0）→ True；[1]（无环）→ False。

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

def make_cycle_list(arr, pos):
    head = make_list(arr)     # 用数组建普通链表：3 → 2 → 0 → -4 → None，head 是第一个节点（值 3）
    if pos == -1:             # 无环：什么都不接，原样返回
        return head
    tail = head               # 造一个“游标”指向开头，准备找尾节点
    while tail.next:          # 找尾节点, 一直走到最后一个节点（它的 next 是 None）
        tail = tail.next
    target = head             # 游标回到开头，准备找“下标 pos 的节点”
    for _ in range(pos):      # 找下标 pos 的节点, 从头走 pos 步。pos = 1 → 走 1 步 → target 落在 2（下标 1）。_ 表示“循环变量用不上”
        target = target.next
    tail.next = target        # 尾接回去 → 环, 把尾节点 -4 的 next 从 None 改成指向 2
    return head               # 返回头节点 3（链表入口没变，环在尾巴上）

    # head = make_list(arr)
    # if pos == -1:
    #     return head
    # nodes = []
    # cur = head
    # while cur:
    #     nodes.append(cur)
    #     cur = cur.next
    # nodes[-1].next = nodes[pos]    # 尾节点 接 下标 pos 的节点
    # return head

def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:       # 写的时候卡在了这一步
        slow = slow.next            # 慢的走 1 步
        fast = fast.next.next       # 快的走 2 步
        if slow is fast:            # 相遇 → 有环
            return True
    return False    

print(has_cycle(make_cycle_list([3, 2, 0, -4], 1)))   # True
print(has_cycle(make_cycle_list([1, 2], 0)))          # True
print(has_cycle(make_cycle_list([1], -1)))            # False
