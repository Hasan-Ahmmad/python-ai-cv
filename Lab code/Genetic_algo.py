# 8- Queen problem

"""Lab 7: 8-Queens with value (integer) encoding.
chromosome[i] = row (1..8) of the queen in column i."""
import random

N = 8
MAX_PAIRS = N * (N - 1) // 2                      # 28 = perfect score

def fitness(ch):
    """Number of NON-attacking pairs of queens."""
    attacks = 0
    for i in range(N):
        for j in range(i + 1, N):
            if ch[i] == ch[j] or abs(ch[i] - ch[j]) == j - i:
                attacks += 1
    return MAX_PAIRS - attacks

def select(pop):
    return max(random.sample(pop, 3), key=fitness)

def crossover(a, b):
    k = random.randint(1, N - 1)
    return a[:k] + b[k:]

def mutate(ch, pm=0.1):                            # random resetting
    return [random.randint(1, N) if random.random() < pm else g for g in ch]

def solve(pop_size=100, max_gen=500):
    pop = [[random.randint(1, N) for _ in range(N)] for _ in range(pop_size)]
    for gen in range(max_gen + 1):
        pop.sort(key=fitness, reverse=True)
        if gen % 10 == 0 or fitness(pop[0]) == MAX_PAIRS:
            print(f"Gen {gen:3d}: best = {pop[0]}  fitness = {fitness(pop[0])}/28")
        if fitness(pop[0]) == MAX_PAIRS:
            return pop[0]
        pop = pop[:2] + [mutate(crossover(select(pop), select(pop)))
                         for _ in range(pop_size - 2)]
    return pop[0]

def show(ch):
    for r in range(1, N + 1):
        print(" ".join("Q" if ch[c] == r else "." for c in range(N)))

if __name__ == "__main__":
    random.seed(2)
    sol = solve()
    print(); show(sol)