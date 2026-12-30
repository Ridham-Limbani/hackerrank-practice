# https://www.hackerrank.com/challenges/text-wrap/problem
# HackerRank: Text Wrap
#
# Wrap the input string at the requested width and print the resulting lines.

import textwrap

# manual loop logic.
def wrap_manual(string,max_width):
    lines=[]
    for i in range(0,len(string),max_width):
        lines.append(string[i:i+max_width])
    return "\n".join(lines)



def wrap(string, max_width):
    return textwrap.fill(string, max_width)


if __name__ == "__main__":
    string = input()
    max_width = int(input())
    print(wrap(string, max_width))
    print(wrap_manual(string, max_width))
