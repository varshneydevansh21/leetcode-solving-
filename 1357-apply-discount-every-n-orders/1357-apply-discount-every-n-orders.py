from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.count = 0
        self.discount_factor = (100 - discount) / 100
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        prices = self.price_map
        total = sum(prices[p] * a for p, a in zip(product, amount))
        
        if self.count == self.n:
            self.count = 0
            return total * self.discount_factor
            
        return float(total)