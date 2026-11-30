class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        bill = 0
        for pid, amt in zip(product, amount):
            bill += self.price_map[pid] * amt

        if self.customer_count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)