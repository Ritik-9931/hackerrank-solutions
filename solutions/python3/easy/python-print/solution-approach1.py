# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-print/problem?isFullScreen=true
# Problem     Print Function
# Difficulty  Easy
# Subdomain   Introduction
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 11:11 p.m.
# ──────────────────────────────────────────────────

if __name__ == '__main__':
    n = int(input())
    res = ""
    for i in range(1, n + 1):
        res += str(i)
    print(res)
