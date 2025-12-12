import bisect

def lis_length(arr):
    piles = []
    for x in arr:
        pos = bisect.bisect_left(piles, x)
        if pos == len(piles):
            piles.append(x)
        else:
            piles[pos] = x
    return len(piles)

def lis_full(arr):
    n = len(arr)
    if n == 0:
        return []

    # dp[i] = length of LIS ending at i
    dp = [1] * n
    parent = [-1] * n  # track predecessors

    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                parent[i] = j

    # find index of LIS end
    max_len = max(dp)
    idx = dp.index(max_len)

    # reconstruct LIS
    lis = []
    while idx != -1:
        lis.append(arr[idx])
        idx = parent[idx]

    lis.reverse()
    return lis

if __name__ == "__main__":
    arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]

    print("Input array:")
    print(arr)
    print()

    print("LIS length =", lis_length(arr))
    print("LIS subsequence =", lis_full(arr))
