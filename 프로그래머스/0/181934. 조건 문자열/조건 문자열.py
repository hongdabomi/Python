def solution(ineq, eq, n, m):
    answer = 0
    if n >=m:
        if ineq == ">" and eq == "=":
            return 1
        elif ineq == ">" and eq == "!":
            return 1
    if n <=m:    
        if ineq == "<" and eq == "=":
            return 1
        elif ineq == "<"and eq == "!":
            return 1
    else:
        return 0
            
    return answer