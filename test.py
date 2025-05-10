import sys


def main():
    n = input().split()
    for i in range(len(n)):
        n[i] = int(n[i])
    print()
    return n


if __name__ == "__main__":
    print(main())
