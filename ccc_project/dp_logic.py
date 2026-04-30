def max_score(hours, scores, total_time):
    n = len(hours)
    dp = [[0 for _ in range(total_time + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for t in range(total_time + 1):
            if hours[i-1] <= t:
                dp[i][t] = max(
                    dp[i-1][t],
                    dp[i-1][t - hours[i-1]] + scores[i-1]
                )
            else:
                dp[i][t] = dp[i-1][t]

    return dp[n][total_time]