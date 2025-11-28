def fibUpTo(n):
    a, b = 0, 1
    out = []
    while a <= n:
        out.append(a)
        a, b = b , a + b
    return out

if __name__ == "__main__":
    print(fibUpTo(100))