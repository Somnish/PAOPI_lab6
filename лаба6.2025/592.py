pos = input("Введть індекс шахової" \
" клітинки для слона: ").strip()   

letters = "abcdefgh"
col = 0

for i in range(8):
    if letters[i] == pos[0]:
        col = i + 1

row = int(pos[1])

for i in range(8, 0, -1):
    for j in range(1, 9):
        if i == row and j == col:
            print("B", end=" ")
        elif (i - row == j - col) or (i - row == col - j):
            print("*", end=" ")
        else:
            print(".", end=" ")
    print()
