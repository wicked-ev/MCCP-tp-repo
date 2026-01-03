def combination(n, p, map):
    if p == 0 or p == n:
        return 1
    if p > n:
        return 0
    if n == 0:
        return 0

    key = getKey(n, p)
    if key in map:
        return map[key]

    res = combination(n - 1, p - 1, map) + combination(n - 1, p, map)
    map[key] = res

    return res


def getKey(n, p):
    return str(n) + str(p)


def main():
    n = int(input("input n: "))
    p = int(input("input p: "))
    map = {}
    # nis number of items, p size of smaple
    res = combination(n, p, map)
    print(f"resault: {res}")


if __name__ == "__main__":
    main()
