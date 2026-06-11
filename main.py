import math


def task1():

    print("ЗАДАЧА 1")

    alpha = 0.5
    n_day = 24
    k = 3

    lam = n_day / 24
    mu = 1 / alpha
    rho = lam / mu

    print(f"λ = {lam:.5f}")
    print(f"μ = {mu:.5f}")
    print(f"ρ = {rho:.5f}")

    for channels in range(1, 20):

        s = 0

        for i in range(channels + 1):
            s += rho ** i / math.factorial(i)

        p0 = 1 / s

        p_otk = (rho ** channels /
                 math.factorial(channels)) * p0

        q = 1 - p_otk

        if q >= 0.95:
            print("Минимальное число каналов =", channels)
            break

    s = 0
    for i in range(k + 1):
        s += rho ** i / math.factorial(i)

    p0 = 1 / s

    states = []

    for i in range(k + 1):
        pi = (rho ** i / math.factorial(i)) * p0
        states.append(pi)

    p_otk = states[-1]
    q = 1 - p_otk
    a = lam * q

    k_sr = rho * q
    eta = k_sr / k

    print("\nВероятности состояний")

    for i, p in enumerate(states):
        print(f"p{i} = {p:.6f}")

    print("\nХарактеристики")
    print("Pотк =", round(p_otk, 6))
    print("Q =", round(q, 6))
    print("A =", round(a, 6))
    print("Среднее число занятых каналов =", round(k_sr, 6))
    print("Коэффициент загрузки =", round(eta, 6))


def task2():

    lam = 130 / 24
    t = 8
    alpha = 2

    mu = 60 / t

    rho = lam / mu

    print(f"λ = {lam:.5f}")
    print(f"μ = {mu:.5f}")
    print(f"ρ = {rho:.5f}")

    kmin = 1

    while rho / kmin >= 1:
        kmin += 1

    print("Минимальное число каналов =", kmin)

    p0 = 1 - rho

    Lq = rho ** 2 / (1 - rho)

    Ls = rho / (1 - rho)

    Tq = Lq / lam

    Ts = Ls / lam

    print("\nХарактеристики при kmin")

    print("p0 =", round(p0, 6))
    print("Lоч =", round(Lq, 6))
    print("Lсист =", round(Ls, 6))
    print("Tоч =", round(Tq, 6))
    print("Tсист =", round(Ts, 6))

    best_k = None
    best_c = 10 ** 9

    for k in range(kmin, 10):

        c = k + alpha * (1 / mu) / lam

        if c < best_c:
            best_c = c
            best_k = k

    print("\nОптимальное число каналов =", best_k)
    print("Минимальная функция затрат =", round(best_c, 6))

    n = 4

    p = 1 - rho ** (n + 2)

    print("P(очередь <= 4 заявок) =", round(p, 6))


def task3():
    lam = 6
    k = 2
    n = 12
    t = 3
    T = 12
    C = 90

    mu = 60 / t

    rho = lam / mu

    print(f"ρ = {rho:.5f}")

    p0 = 1

    norm = 0

    for i in range(k + n + 1):

        if i <= k:
            norm += rho ** i / math.factorial(i)

        else:
            norm += rho ** i / (
                math.factorial(k) * k ** (i - k)
            )

    p0 = 1 / norm

    probs = []

    for i in range(k + n + 1):

        if i <= k:
            p = (rho ** i / math.factorial(i)) * p0
        else:
            p = (
                rho ** i /
                (math.factorial(k) * k ** (i - k))
            ) * p0

        probs.append(p)

    p_otk = probs[-1]

    q = 1 - p_otk

    A = lam * q

    loss = C * lam * p_otk * T

    print("Pотк =", round(p_otk, 8))
    print("Q =", round(q, 8))
    print("A =", round(A, 8))
    print("Потери =", round(loss, 8))


def task4():
    lam = 0.5
    k = 3
    t = 2
    omega = 10
    C = 150

    mu = 1 / t

    rho = lam / mu

    print(f"ρ = {rho:.5f}")

    Lq = rho ** 2 / (k * (1 - rho / k))

    Ls = Lq + rho

    Tq = Lq / lam

    Ts = Ls / lam

    p_service = math.exp(-Tq / omega)

    nu_leave = omega * Lq

    losses = C * nu_leave

    print("Вероятность обслуживания =", round(p_service, 6))
    print("Lоч =", round(Lq, 6))
    print("Lсист =", round(Ls, 6))
    print("Tоч =", round(Tq, 6))
    print("Tсист =", round(Ts, 6))
    print("Потери =", round(losses, 6))


def task5():
    n = 25
    k_month = 3
    t = 1.5
    P = 80

    lam = k_month / 30

    mu = 1 / t

    rho = lam / mu

    p0_inv = 0

    for i in range(n + 1):
        p0_inv += (
            math.factorial(n)
            /
            math.factorial(n - i)
        ) * rho ** i

    p0 = 1 / p0_inv

    probs = []

    for i in range(n + 1):

        pk = (
            math.factorial(n)
            /
            math.factorial(n - i)
        ) * rho ** i * p0

        probs.append(pk)

    limit = math.ceil(n * P / 100)

    prob_active = sum(probs[:n - limit + 1])

    avg_failed = 0

    for i, p in enumerate(probs):
        avg_failed += i * p

    A = mu * (1 - p0)

    print("Вероятность >=80% исправных =", round(prob_active, 6))
    print("Среднее число неисправных =", round(avg_failed, 6))
    print("Абсолютная пропускная способность =", round(A, 6))


def task6():
    k = 5
    n = 24
    lam = 0.5
    t = 1.5

    mu = 1 / t

    probs = []

    norm = 0

    for i in range(n + 1):

        if i <= k:

            value = (
                math.factorial(n)
                /
                math.factorial(n - i)
            ) * (lam / mu) ** i

        else:

            value = (
                math.factorial(n)
                /
                math.factorial(n - i)
            ) * (lam / mu) ** i / (
                math.factorial(k) *
                k ** (i - k)
            )

        probs.append(value)
        norm += value

    probs = [p / norm for p in probs]

    p0 = probs[0]

    Ls = sum(i * probs[i] for i in range(len(probs)))

    busy = 0

    for i, p in enumerate(probs):
        busy += min(i, k) * p

    free = k - busy

    queue = max(0, Ls - busy)

    A = mu * busy

    q = A / (n * lam)

    p_queue = sum(probs[k + 1:])

    Tq = queue / A if A != 0 else 0

    Ts = Ls / A if A != 0 else 0

    print("P0 =", round(p0, 8))
    print("Lоч =", round(queue, 6))
    print("Lсист =", round(Ls, 6))
    print("Свободных каналов =", round(free, 6))
    print("Занятых каналов =", round(busy, 6))
    print("Абсолютная пропускная способность =", round(A, 6))
    print("Относительная пропускная способность =", round(q, 6))
    print("Вероятность очереди =", round(p_queue, 6))
    print("Tоч =", round(Tq, 6))
    print("Tсист =", round(Ts, 6))

task1()
task2()
task3()
task4()
task5()
task6()