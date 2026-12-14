

def main():
    string = input().strip()
    n = len(string)

    lps = [0] * n
    j = 0
    for i in range(1, n):
        while j and string[i] != string[j]:
            j = lps[j-1]
        if string[i] == string[j]:
            j += 1
            lps[i] = j
    mid = max(lps[:-1], default=0)
    last_letter = lps[-1]

    while last_letter > mid:
        last_letter = lps[last_letter - 1]
    print(string[:last_letter] if last_letter else -1)

main()