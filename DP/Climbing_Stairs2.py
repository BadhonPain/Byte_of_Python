memo = {}
def climbingStairs(n):
    if n in memo:
        return memo[n]

    if n<= 2:
        return n
    
    memo[n] = climbingStairs(n-1) + climbingStairs(n-2)
    return memo[n]

print(climbingStairs(6))