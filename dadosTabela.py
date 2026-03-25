import pandas as pd

tabelaClientes = pd.read_csv('tabelaClientes.csv')
tabelaClientes.dropna(inplace = True)

class Cliente:
    def __init__(self, nome, plano, vencimento, situacao):
        self.nome = nome
        self.plano = plano
        self.vencimento = vencimento
        self.situacao = situacao

clientes = []
clientes_devendo = []

for _, linha in tabelaClientes.iterrows():
    clientes.append(
        Cliente(
            linha["Cliente"],
            linha["Plano"],
            linha["Vencimento"],
            linha["Situação"]
        )
    )
    
#for x in range(len(clientes)):
    #print("Cliente n° " + str(x) + " - Nome: " + clientes[x].nome + " - Plano: " + clientes[x].plano + 
    #" - Vencimento: " + clientes[x].vencimento + " - Situação: " + clientes[x].situacao)

clientes_devendo = tabelaClientes[tabelaClientes["Situação"] == "Atraso"]

def mostrarClientesDevendo():
    print("Clientes devendo: " + str(len(clientes_devendo)))
    print(clientes_devendo)

def mensagemCobranca(id_cliente):
    c = clientes_devendo.loc[id_cliente]
    return f"Olá, {c.Cliente}! Tudo bem? Faço parte da LAF Cobranças, e estou entrando em contato para falar do ATRASO no pagamento do seu plano <<{c.Plano.upper()}>> com vencimento no dia {c.Vencimento}"
    #O f"" serve para formatar uma string com {variaveis} dentro

def tamanhoMsg(msg):
    return len(msg)

print(tamanhoMsg("olá"))

#mostrarClientesDevendo()
#print(mensagemCobranca(teste))