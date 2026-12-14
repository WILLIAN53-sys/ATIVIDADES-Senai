def estaisticas(nums):
    total = sum(nums)
    media = total / len(nums)
    return total, media

t, m = estaisticas({8, 9, 7})
print(f"Total: {t}, Media: {m} ")

t1, m1 = estaisticas({1})
print(f"Total: {t1}, Média: {m1} ")

def somar(a, b):
    return a + b
def subtrair(a, b):
    return a - b
def multiplicar(a , b):
    return a * b
def dividir(a , b):
    if b == 0: 
        return "Erro!"
    return a / b

while True:
    op = input("Operação (+-*/0): ")
    if op == "0": break
    a = float(input("Num 1: "))
    b = float(input("Num 2: "))
    # chamar função conforme 'op'
    if op == "+":
        print(f"O resultado: {somar(a,b)}")
    if op == "-":
        print(f"O resultado: {subtrair(a,b)}")
    if op == "*":
        print(f"O resultado: {multiplicar(a,b)}")
    if op == "/":
        print(f"O resultado: {dividir(a,b)}")

