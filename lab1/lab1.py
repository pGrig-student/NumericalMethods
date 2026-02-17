import math

def f(x):
    return 3 * x **2 + math.tan(x)

a = -0.5
b = 0.5
epsilon = 1e-4


def left_rectangle(n):
    h = (b - a) / n
    S = f(a)
    for i in range(1, n):
        x = a + i * h
        y = f(x)
        S = S + y
    return S * h

def right_rectangle(n):
    h = (b - a) / n
    S = f(b)
    for i in range(1, n):
        x = a + i * h
        y = f(x)
        S = S + y
    return S * h

def trapezoidal(n):
    h = (b - a) / n

    S = (f(a) + f(b)) / 2

    for i in range(1, n):
        x = a + i * h
        S = S + f(x)

    return S * h


def simpsons(n):
    if n % 2 != 0: n += 1  # n має бути парним
    h = (b - a) / n

    S = f(a) + f(b)

    k = 1
    for i in range(1, n):
        y = f(a + i * h)


        S = S + y * (3 + k)

        k = -k

    result = S * (h / 3)
    return result



print(f"Завдання: Інтеграл від -0.5 до 0.5 (3x^2 + tg(x))")
print("-" * 60)

n_fixed = 30
print(f"1. Результати при n = {n_fixed}:")
print(f"   Ліві прямокутники:   {left_rectangle(n_fixed):.6f}")
print(f"   Праві прямокутники:  {right_rectangle(n_fixed):.6f}")
print(f"   Трапеції:            {trapezoidal(n_fixed):.6f}")
print(f"   Сімпсон:             {simpsons(n_fixed):.6f}")
print("-" * 60)

print(f"2. Обчислення з точністю epsilon <= {epsilon}:")

methods = [
    ("Ліві прямокутники", left_rectangle),
    ("Праві прямокутники", right_rectangle),
    ("Трапеції        ", trapezoidal),
    ("Сімпсон         ", simpsons)
]

print(f"{'Метод':<20} | {'Результат':<10} | {'Крок n':<6} | {'Похибка'}")

for name, method_func in methods:
    n = 2
    prev_integral = method_func(n) # грубе розбиття на дві частини

    if "Сімпсон" in name:
        runge_coef = 15
    elif "Трапеції" in name:
        runge_coef = 3
    else:
        runge_coef = 1

    while True:
        n *= 2
        curr_integral = method_func(n)

        current_error_M = abs(curr_integral - prev_integral)

        if current_error_M <= runge_coef * epsilon:
            final_error = current_error_M / runge_coef
            print(f"{name:<20} | {curr_integral:.6f} | n={n:<4} | {final_error:.6e}")
            break

        prev_integral = curr_integral