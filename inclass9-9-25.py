def merge(a: list[int], b: list[int]) -> list[int]:
    i = 0
    j = 0
    k = list[int] # new list

    while len(a) < i:
        if a[i] < b[j]:
            k.append(a[i])
            i += 1
        elif a[i] > b[j]:
            k.append(b[j])
            j += 1

    if len(b) != j:
        k.extend(b[j:])

def main() -> None:
    a = [1, 2, 3, 4, 7]
    b = [2, 4, 6, 9, 10]
    merge(a, b)

if __name__ == "__main__":
    main()