# %%

# Puxando dados da API e transformando em arquivo Python, para DICT
from collections import Counter
import random
import requests

url = "https://valorant-api.com/v1/agents"
resp = requests.get(url)
dados = resp.json()              
              
# Função que conecta o que o usuário escolheu até a função desejada.
def choice(option):
       if option == "1":
                     pesquisar(input("Qual agente? \n").lower())
                     
       elif option == "2":
                     listar()
                     
       elif option == "3":
                     roles(input("""
Qual role?
Duelist
Sentinel
Initiator
Controller
""").lower())
                     
       elif option == "4":
                     skills(input("Qual agente? \n").lower())          

       elif option == "5":
                     sorteio()
       elif option == "6":
                     estatisticas()
# Função que busca o agente pelo nome e entrega informações sobre ele
def pesquisar(agente):
       encontrado = False

       for name in dados["data"]:
              if agente == name["displayName"].lower():
                     encontrado = True
                     print(f"""
=======================
       {name["displayName"].upper()}
=======================
Descrição: {name["description"]}
Posição: {name["role"]["displayName"]}""")
                     for i, abilities in enumerate(name["abilities"], start=1):
                                          print(f"Ability {i}: {abilities["displayName"]}")
       if not encontrado:
              print("Digite um agente válido!")
# Função que lista todos os agentes
def listar():
       for i, name in enumerate(dados["data"], start=1):
              print(i, name["displayName"])
# Função que lista todos os agentes de determinada função
def roles(role):
       encontrado = False
       for agent in dados["data"]:
              if agent["role"] is not None:
                     if role == agent["role"]["displayName"].lower():
                            encontrado = True
                            print(agent["displayName"])
       if not encontrado:
              print("Digite uma posição válida!")
# Função que lista habilidades de um agente
def skills(agente):
       encontrado = False
       for name in dados["data"]:
                     if agente == name["displayName"].lower():
                         encontrado = True
                         for i, abilities in enumerate(name["abilities"], start=1):
                                                     print(f"Habilidade {i}: {abilities["displayName"]}")   
       if not encontrado:
              print("Digite um agente válido!")
# Função que sorteia um agente
def sorteio():
        agente = random.choice(dados["data"])
        print(f"""
================================
       SORTEADOR DE AGENTE
================================

O agente escolhido foi: {agente["displayName"]}!
""")
# Função que informa estatíscas do jogo
def estatisticas():
       roles_filter = []
       for name in dados["data"]:
                if name["role"] is not None:
                        roles_filter.append(name["role"]["displayName"])
                     
       qtd = Counter(roles_filter)   

       print(f"""
================================
       AGENT STATISTICS
================================

Total de agentes: {len(roles_filter)}

Duelists: {qtd["Duelist"]}
Controllers: {qtd["Controller"]}
Initiators: {qtd["Initiator"]}
Sentinels: {qtd["Sentinel"]} 
Média de habilidades por agente: """)
       qtd = []
       for name in dados["data"]:
              if name["abilities"] is not None:
                     qtd.append(len(name["abilities"]))
       print(round(sum(qtd) / len(qtd), 2))

# Menu que retorna depois de informar o que precisa, exceto caso o input seja 0
while True:
       options = ["1", "2", "3", "4", "5", "6", "0"]
       agente = input("""
================================
       VALORANT EXPLORER
================================

1 - Pesquisar agente
2 - Listar todos os agentes
3 - Filtrar agentes por função
4 - Ver habilidades de um agente
5 - Sorteio de agente
6 - Estatísticas
0 - Sair

Escolha uma opção:
""")
       if agente == "0":
               break
       elif agente in options:
               choice(agente)
       else:
               print("Digite uma opção válida!")



