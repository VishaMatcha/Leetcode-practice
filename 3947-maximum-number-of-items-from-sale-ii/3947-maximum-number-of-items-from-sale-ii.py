class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1

        multiples_of_factor = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] == 0:
                continue
            total_mult = 0
            for mult in range(f, n + 1, f):
                total_mult += freq[mult]
            multiples_of_factor[f] = total_mult

        # Each bundle: (gain_per_cost_key, price, gain_per_copy, max_units)
        # To maximize copies per budget, sort by -gain_per_copy / price (cross-multiplied to avoid float)
        bundles = []
        for factor, price in items:
            if price > budget:
                continue
            bonus = max(0, multiples_of_factor[factor] - 1)
            if bonus > 0:
                bundles.append((price, 2, bonus))
            bundles.append((price, 1, budget // price))

        # Sort by highest (gain / price) first
        from functools import cmp_to_key

        def cmp(a, b):
            p1, g1, _ = a
            p2, g2, _ = b
            # Compare g1/p1 vs g2/p2 => g1*p2 vs g2*p1
            lhs = g1 * p2
            rhs = g2 * p1
            if lhs != rhs:
                return -1 if lhs > rhs else 1
            return p1 - p2

        bundles.sort(key=cmp_to_key(cmp))

        total_copies = 0
        rem = budget
        for price, gain_per_copy, max_units in bundles:
            if rem < price:
                continue
            take = min(max_units, rem // price)
            total_copies += take * gain_per_copy
            rem -= take * price

        return total_copies