pos = input("Введть індекс шахової клітинки для тури: ")   

letters = 'abcdefgh'

for i in range(8):
    if letters[i] == pos[0]:
        col = i

row = int(pos[1]) - 1

for i in range(7, -1, -1):
    for j in range(8):
        if i == row and j == col:
            print('R', end=' ')
        elif i == row or j == col:
            print('*', end=' ')
        else:
            print('.', end=' ')
    print()
