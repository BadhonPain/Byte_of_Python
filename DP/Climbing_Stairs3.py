
def climbingStairs(n):
    arr = [0]*(n+1)
    arr[1] = 1
    arr[2] = 2
    if n in arr:
        return arr[n]

    for i in range(3,n+1):
         arr[i] = arr[i-1]+arr[i-2]

    return arr[n]

print(climbingStairs(6))