text = input("Input your text: ")

l_text = text.lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"

count = [0] * 26

for ch in l_text:
    for i in range(26):
        if ch == alphabet[i]:
            count[i] += 1

#виводиться кількість літер в тексті
for i in range(26):
    print(count[i], end=" ")