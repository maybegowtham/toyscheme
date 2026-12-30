def chunk(n, things):
    if len(things) < n:
        return [things]
    return [things[:n]] + chunk(n, things[n:])

def chunk(n, things, chunks=[]):
    if not things:
        return chunks
    return chunk(n, things[n:], chunks + [things[:n]])

def chunk(n, things):
    chunks = []
    while True:
        if not things:
            return chunks
        n, things, chunks = n, things[n:], chunks + [things[:n]]

from itertools import chain

def maximum_pieces(text, pieces):
    if not text:
        return 0
    return max((1 + maximum_pieces(text.removeprefix(piece), pieces)
        for piece in pieces if text.startswith(piece)),
        default=float('-inf'))

def count_inversions(things, reversals):
    def inversions(things):
        if not things:
            return 0
        return sum(thing < things[0] for thing in things[1:]) + inversions(things[1:])
    if not reversals:
        return []
    things = list(reversed(things[:reversals[0]])) + things[reversals[0]:]
    return [inversions(things)] + count_inversions(things, reversals[1:])

# print(maximum_pieces('aaaaa', ['a', 'aa']))
# print(count_inversions([1,2,3,4,5], [1,2,3,4]))

from random import *
def probability(f, n=1000000):
    def passed(f, i):
        pass_count = 0
        for i in range(i):
            if f():
                pass_count += 1
        return pass_count
    return passed(f, n) / n

winnings = [1,2,3,4]
tickets = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]

def draw(n, tickets, winnings):
    if n == 0:
        return 0
    picked = choice(tickets)
    if picked in winnings:
        return 1 + draw(n - 1, tickets, winnings)
    else:
        return draw(n - 1, tickets, winnings)

x = 0
y = 1

def random_point():
    return (uniform(-1, 1), 0)
def f():
    point = random_point()
    return point[x] < 0

# print(probability(f))
from functools import *

@cache
def deletes(a, b):
    if not b:
        return len(a)
    if not a:
        return len(b)
    if a[0] == b[0]:
        return deletes(a[1:], b[1:])
    else:
        return 1 + min(deletes(a[1:], b), deletes(a, b[1:]))

@cache
def deletes(a, i, b, j):
    if len(b) == j:
        return 1 + deletes(a, i + 1, b, j)
    if len(a) == i:
        return 1 + deletes(a, i, b, j + 1)
    if a[i] == b[j]:
        return deletes(a, i + 1, b, j + 1)
    else:
        return 1 + min(deletes(a, i + 1, b, j), deletes(a, i, b, j + 1))

def change(coins, amount):
    if amount == 0:
        return 0
    if not coins or amount < 0:
        return float('inf')
    return min(1 + change(coins, amount - coins[0]), change(coins[1:], amount))

def change(coins, amount):
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')
    return min(1 + change(coins, amount - coin) for coin in coins)

# memo is [-1] * (amount + 1)
def change(coins, amount, memo):
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')
    if memo[amount] == -1:
        memo[amount] = min(1 + change(coins, amount - coin, memo) for coin in coins)
    return memo[amount]