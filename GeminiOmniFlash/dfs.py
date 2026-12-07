def has_cycle(graph: dict) -> bool:
    visiting = set()
    visited = set()

    def dfs(node) -> bool:
        if node in visiting:
            return True
        if node in visited:
            return False

        visiting.add(node)
        for neighbor in graph.get(node, ()):
            if dfs(neighbor):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(dfs(node) for node in graph)

# Graph with a cycle: 0 -> 1 -> 2 -> 0
print(has_cycle({0: [1], 1: [2], 2: [0]})) 

# Directed Acyclic Graph (DAG): 0 -> 1 -> 2
print(has_cycle({0: [1], 1: [2], 2: []}))   # False


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = []
num = 2
while len(primes) < 50:
    if is_prime(num):
        primes.append(num)
    num += 1

print("Count:", len(primes))
print("50th prime:", primes[-1])
print("Sum of first 50 primes:", sum(primes))