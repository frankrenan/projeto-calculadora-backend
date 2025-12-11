# Função para adição
def adicionar(x, y):
    """Retorna a soma de x e y"""
    return x + y

# Função para subtração
def subtrair(x, y):
    """Retorna a diferença entre x e y"""
    return x - y

# Função para multiplicação
def multiplicar(x, y):
    """Retorna o produto de x e y"""
    return x * y

# Função para divisão
def dividir(x, y):
    """Retorna o quociente da divisão de x por y.
    Inclui tratamento para divisão por zero."""
    if y == 0:
        return "Erro: Divisão por zero!"
    return x / y

def calculadora():
    print("Selecione a operação:")
    print("1 - Adição (+)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")
    print("5 - Sair")
    
    while True:
        # Pede a escolha da operação ao usuário
        escolha = input("Digite sua escolha (1/2/3/4/5): ")

        # Verifica se a escolha é válida
        if escolha in ('1', '2', '3', '4'):
            try:
                # Pede a entrada dos números. Usamos float para aceitar números decimais.
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Entrada inválida. Por favor, digite um número.")
                continue

            # Realiza a operação com base na escolha
            if escolha == '1':
                resultado = adicionar(num1, num2)
                operador = '+'
            elif escolha == '2':
                resultado = subtrair(num1, num2)
                operador = '-'
            elif escolha == '3':
                resultado = multiplicar(num1, num2)
                operador = '*'
            elif escolha == '4':
                resultado = dividir(num1, num2)
                operador = '/'
            
            # Exibe o resultado. A verificação para 'Erro' evita formatar a string de erro.
            if isinstance(resultado, str):
                print(resultado) # Exibe "Erro: Divisão por zero!"
            else:
                # Formata a saída de forma clara
                print(f"\n{num1} {operador} {num2} = {resultado}\n")

        elif escolha == '5':
            print("Encerrando a calculadora. Até mais!")
            break
            
        else:
            print("Opção inválida. Por favor, tente novamente.")

# Chama a função principal para iniciar a calculadora
if __name__ == "__main__":
    calculadora()