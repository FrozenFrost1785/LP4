def fibonacci_iterative(n:int):
    steps = 0
    if n == 1:
        return 0, steps
    elif n == 2:
        return 1, steps
    else:
        dp = [0] * n
        dp[0] = 0
        dp[1] = 1
        for i in range(2,n):
            steps+=1
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n-1], steps
    
def fibonacci_recursive(n:int):
    cache={
        1:0,
        2:1
    }
    step={
        "count":0
    }
    result = helper(n, cache, step)
    return result, step["count"]

def helper(n:int, cache, step):
    step["count"]+=1
    if n in cache:
        return cache[n]
    else:
        cache[n] = helper(n-1, cache, step) + helper(n-2, cache, step)
        return cache[n]
    
n = int(input("Enter the value of n(To find value of nth fibonacci number):"))
fib_itr, itr_steps = fibonacci_iterative(n)
print("Time Complexity of Fibonacci Iterative:O(n)")
print("Space Complexity of Fibonacci Iterative:O(1)")
print(f"Value of nth fibonacci number:{fib_itr} and step count:{itr_steps}")
fib_rec, rec_steps = fibonacci_recursive(n)
print("Time Complexity of Fibonacci Recursive:O(n) for dp but O(2^n) for normal recursion")
print("Space Complexity of Fibonacci Recursive:O(n)")
print(f"Value of nth fibonacci number:{fib_rec} and recursive calls:{rec_steps}")