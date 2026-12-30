# https://www.hackerrank.com/challenges/python-print/problem
# HackerRank: Print Function
#
# Print the integers from 1 through n consecutively, with no separators.

n = int(input())

for i in range(1,n+1):
    print(i,end="")