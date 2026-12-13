# 给定数组 prices，prices[i] 是第 i 天股票价格。你只能选一天买入、之后再某一天卖出（不能先卖后买），求最大利润；赚不到就返回 0。
# [7,1,5,3,6,4] → 5（第 2 天买 1，第 5 天卖 6）
# [7,6,4,3,1] → 0

def most_profit(prices):
    # best = cur = 0                                          # 差分 + 最大子段和
    # for i in range(1, len(prices)):
    #     cur = max(0, cur + (prices[i] - prices[i - 1]))  # 跌了就截断
    #     best = max(best, cur)
    # return best

    # hold = -prices[0]   # 手上持有股票时的最大现金                      # 状态机 DP
    # cash = 0            # 手上不持有股票时的最大现金
    # for price in prices:
    #     hold = max(hold, -price)        # 买：今天买还是之前买更划算
    #     cash = max(cash, hold + price)  # 卖：今天卖还是不卖
    # return cash

    # best = 0                                              # 暴力枚举
    # for i in range(len(prices)):                          # 买入日
    #     for j in range(i + 1, len(prices)):               # 卖出日
    #         best = max(best, prices[j] - prices[i])
    # return best

    min_price = prices[0]                      # 一次遍历
    best = 0
    for price in prices:
        profit = price - min_price
        # if profit > best:
        #     best = profit
        best = max(best, profit)
        min_price = min(min_price, price)
    return best

print(most_profit([7,1,5,3,6,4]))      # [7,1,5,3,6,4] → 5
print(most_profit([7,6,4,3,1]))        # [7,6,4,3,1]   → 0
print(most_profit([1]))                # [1]           → 0   （只有一天，没法买卖）