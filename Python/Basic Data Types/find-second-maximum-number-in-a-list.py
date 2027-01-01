# https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
# HackerRank: Find the Runner-Up Score!
#
# Print the second-highest distinct score.

if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    
    winner=None
    runnerup=None
    for i in arr:
        if winner is None or i>winner:
            runnerup=winner
            winner=i
        elif i !=winner and (runnerup is None or i>runnerup):
            runnerup=i
    print(runnerup)

# Time complexity is O(N) and Space complexity is 0(1)