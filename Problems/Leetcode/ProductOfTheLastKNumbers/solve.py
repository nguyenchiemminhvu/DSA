class ProductOfNumbers:

    def __init__(self):
        self.prefix = []

    def add(self, num: int) -> None:
        if not self.prefix:
            self.prefix.append(num)
        else:
            self.prefix.append(self.prefix[-1] * num)
        
        if num == 0:
            self.prefix = []

    def getProduct(self, k: int) -> int:
        if len(self.prefix) < k:
            return 0
        if len(self.prefix) == k:
            return self.prefix[-1]
        
        return self.prefix[-1] // self.prefix[-k - 1]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)