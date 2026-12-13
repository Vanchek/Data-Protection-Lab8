import math
import sys


def baby_step_giant_step(g: int, h: int, q: int) -> int:
    """
    Знаходить найменше невід'ємне ціле X таке, що (g^X) mod q == h,
    використовуючи алгоритм Baby-step Giant-step зі складністю O(sqrt(q)).
    """
    m = math.isqrt(q) + 1

    # 1. Baby steps: зберігаємо g^j mod q -> j у словник
    # Зберігаємо лише першу появу кожного значення
    baby_steps = {}
    current = 1
    for j in range(m):
        if current not in baby_steps:
            baby_steps[current] = j
        current = (current * g) % q

    # 2. Giant steps: обчислюємо factor = g^(-m) mod q
    # У Python 3.8+ pow(g, -m, q) автоматично знаходить модульне обернене
    factor = pow(g, -m, q)

    gamma = h % q
    for i in range(m):
        if gamma in baby_steps:
            return i * m + baby_steps[gamma]
        gamma = (gamma * factor) % q

    return -1


if __name__ == "__main__":
    line = sys.stdin.readline().split()
    if line:
        G, H, Q = map(int, line)
        print(baby_step_giant_step(G, H, Q))
