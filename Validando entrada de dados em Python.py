def leiaint(msg):
    while True:
        valor = input(msg)
        if valor.isnumeric():
            return valor
        else:
            print("\033[0;31mErro! Digite um valor inteiro.\033[m")
            
numero = leiaint("Digite um numero: ")
print(f"Voce acabou de digitar o numero {numero}")