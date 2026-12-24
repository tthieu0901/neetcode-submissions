class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        maxDay = max(days)
        dp = [-2] * (maxDay + 1)
        for day in days:
            dp[day] = -1

        for day in range(maxDay, 0, -1):
            if dp[day] == -2:
                dp[day] = dp[day + 1]
            else:
                dp[day] = min(
                    costs[0] + (dp[day + 1] if day + 1 <= maxDay else 0),
                    costs[1] + (dp[day + 7] if day + 7 <= maxDay else 0),
                    costs[2] + (dp[day + 30] if day + 30 <= maxDay else 0)
                )

        return dp[days[0]]