class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emails = []
        nEmail = 0
        emailToAccount = {}
        for acc_id, account in enumerate(accounts):
            acc_name = account[0]
            for email in account[1:]:
                if email not in emails:
                    emails.append(email)
                    emailToAccount[email] = acc_name
                    nEmail += 1

        adj = defaultdict(list)
        for account in accounts:
            for i in range(2, len(account)):
                cur_email_id = account[i]
                prev_email_id = account[i - 1]
                adj[cur_email_id].append(prev_email_id)
                adj[prev_email_id].append(cur_email_id)

        visited = set()
        def dfs(node, group):
            if node in visited:
                return 
            visited.add(node)
            group.append(node)

            for neighbor in adj[node]:
                dfs(neighbor, group)

        groups = []
        for email in emails:
            if not email in visited:
                groups.append([])
                dfs(email, groups[-1])

        res = []
        for group in groups:
            acc_name = emailToAccount[group[0]]
            res.append([acc_name] + sorted(group))

        return res

        



