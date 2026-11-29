
class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = [i for i in range(n)]

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            possible = True

            for a, b in restrictions:
                pa = find(a)
                pb = find(b)

                if (pa == pu and pb == pv) or (pa == pv and pb == pu):
                    possible = False
                    break

            if possible:
                parent[pu] = pv
                ans.append(True)
            else:
                ans.append(False)

        return ans
