from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        # Count items by factor value.
        factor_count = [0] * (n + 1)
        for factor, price in items:
            factor_count[factor] += 1

        # divisible_count[f] = number of items whose factor is a multiple of f
        divisible_count = [0] * (n + 1)
        for factor in range(n, 0, -1):
            divisible_count[factor] = factor_count[factor]
            for multiple in range(2 * factor, n + 1, factor):
                divisible_count[factor] += factor_count[multiple]

        min_price = min(price for _, price in items)

        # Each boosted unit gives 2 copies: the purchased copy + one free copy.
        boosted_units = []
        for factor, price in items:
            gain = divisible_count[factor] - 1
            if gain > 0:
                boosted_units.append((price, gain))

        boosted_units.sort()

        # Buy only regular copies of the cheapest item.
        answer = budget // min_price

        spent = 0
        boosted_bought = 0
        i = 0

        while i < len(boosted_units):
            price = boosted_units[i][0]

            # Collect all boosted units having this same price.
            available = 0
            while i < len(boosted_units) and boosted_units[i][0] == price:
                available += boosted_units[i][1]
                i += 1

            # Take as many boosted units from this price group as possible.
            take = min(available, (budget - spent) // price)

            if take > 0:
                remaining = budget - spent - take * price
                total = 2 * (boosted_bought + take) + remaining // min_price
                answer = max(answer, total)

            spent += take * price
            boosted_bought += take

        return answer