def greedy_score(hours, scores, total_time):
    subjects = list(zip(hours, scores))
    
    # Sort by score/hour ratio
    subjects.sort(key=lambda x: x[1]/x[0], reverse=True)

    total_score = 0
    for h, s in subjects:
        if total_time >= h:
            total_time -= h
            total_score += s

    return total_score