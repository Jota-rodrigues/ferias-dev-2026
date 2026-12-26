d = int(input())

sobra = (d - 3) % 8
if sobra == 3:
    print(1)
elif sobra == 4:
    print(2)
else:
    print(3)
print(f"Sobra: {sobra}")