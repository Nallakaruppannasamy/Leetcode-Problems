class Solution(object):
    def accountBalanceAfterPurchase(self, purchaseAmount):
        roundedAmount = ((purchaseAmount + 5) // 10) * 10
        return 100 - roundedAmount