class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        maxDay = max(days)
        memo = [-1] * (maxDay + 1)
        for day in days:
            memo[day] = None

        def pay(cur_day):
            if cur_day > maxDay:
                return 0

            if memo[cur_day] == -1:
                return pay(cur_day + 1)

            if memo[cur_day] != None:
                return memo[cur_day]
            
            memo[cur_day] = min(
                costs[0] + pay(cur_day + 1),
                costs[1] + pay(cur_day + 7),
                costs[2] + pay(cur_day + 30)
            )

            return memo[cur_day]

        return pay(days[0])