# https://www.hackerrank.com/challenges/text-wrap/problem
# HackerRank: Text Wrap
#
# Wrap the input string at the requested width and print the resulting lines.

import textwrap


def wrap(string, max_width):
    return textwrap.fill(string, max_width)


if __name__ == "__main__":
    string = input()
    max_width = int(input())
    print(wrap(string, max_width))
