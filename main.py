
for i in range(1,10,3):
    print(f"{i}=>Python For Loop")

for _ in range(1,10,3):
    print(f"Python for Loop")


text = "Python"
for i in text:
    print(i)

for i in range(len(text)):
    print(text[i])

for i in range(len(text)-1,-1,-1):
    print(text[i])

for i in range(1, 10):
    print(i)

my_list = ["Rizwan", "Rafee", "Rowan"]
for i in my_list:
    print(i)

sum = 0
for i in range(1,5):
    sum += i
    print(f" Till i= {i}, Sum = {sum} ")
print(f"Total Sum = {sum}")