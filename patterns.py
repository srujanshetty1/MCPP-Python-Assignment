def multiples_grid(n=10):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()

def star_pyramid(rows=5):
    for i in range(1, rows + 1):
        for j in range(rows - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()

if __name__ == "__main__":
    # Runs only when you execute patterns.py directly
    multiples_grid()
    star_pyramid()