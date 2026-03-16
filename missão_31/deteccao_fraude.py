import random
import time

# função para gerar lista de clientes
def gerar_clientes():
    clientes = []
    c = random.randint(0, 100000)

    for i in range(c):
        lista_cliente = []
        t = random.randint(0, 1000)
        lista_cliente.append(t)
        clientes.append(lista_cliente)

    return clientes


# função para gerar transações
def gerar_transacoes(clientes):
    clientes_transacoes = []

    for cliente in clientes:
        lista_transacoes = []
        t = cliente[0]

        for i in range(t):
            v = round(random.uniform(0.00, 20000.00), 2)
            lista_transacoes.append(v)

        clientes_transacoes.append(lista_transacoes)

    return clientes_transacoes


# função para analisar transações
def analisar_transacoes(clientes):
    clientes_validos = []

    for cliente in clientes:
        lista_valida = []
        contador = 0

        for v in cliente:

            if v <= 0:
                continue

            if v > 10000:
                print("Fraude detectada no cliente! Sistema interrompido por segurança. Valor encontrado: R$", v)
                break

            lista_valida.append(v)
            contador += 1

        clientes_validos.append(lista_valida)

    return clientes_validos


# função para imprimir transações
def imprimir_transacoes(clientes):
    n = 1
    for cliente in clientes:
        print("Cliente", n, ":", cliente)
        print("Número de transações válidas:", len(cliente))
        n += 1


def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    clientes = gerar_transacoes(clientes)
    clientes = analisar_transacoes(clientes)
    imprimir_transacoes(clientes)

    fim = time.perf_counter()
    tempo_total = fim - inicio
    print("O programa demorou:", tempo_total, "segundos")


main()