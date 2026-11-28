
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                gain[i] += freq[j]

            gain[i] -= 1

        items.sort(key=lambda x: x[1])

        min_price = items[0][1]
        ans = 0

        for factor, price in items:

            if price >= 2 * min_price:
                break

            count = min(gain[factor], budget // price)

            ans += count * 2
            budget -= count * price

        ans += budget // min_price

        return ans
