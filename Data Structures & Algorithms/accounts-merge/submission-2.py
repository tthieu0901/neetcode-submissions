class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emailId = {}
        emails = []
        nEmail = 0
        emailToAccount = {}
        for acc_id, account in enumerate(accounts):
            acc_name = account[0]
            for email in account[1:]:
                if email not in emailId:
                    emails.append(email)
                    emailToAccount[email] = acc_name
                    emailId[email] = nEmail
                    nEmail += 1

        
        adj = [list() for _ in range(nEmail)]
        for account in accounts:
            for i in range(2, len(account)):
                cur_email_id = emailId[account[i]]
                prev_email_id = emailId[account[i - 1]]
                adj[cur_email_id].append(prev_email_id)
                adj[prev_email_id].append(cur_email_id)

        visited = [False] * nEmail
        def dfs(node, group):
            if visited[node]:
                return 
            visited[node] = True
            group.append(emails[node])

            for neighbor in adj[node]:
                dfs(neighbor, group)

        groups = []
        for i in range(nEmail):
            if not visited[i]:
                groups.append([])
                dfs(i, groups[-1])

        res = []
        for group in groups:
            acc_name = emailToAccount[group[0]]
            res.append([acc_name] + sorted(group))

        return res

        



