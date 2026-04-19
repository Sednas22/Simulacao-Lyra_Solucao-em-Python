# Limpa o terminal windows, mac ou linuz
import os
os.system("cls" if os.name == "nt" else "clear")

#Dados de autenticação de usuários e controle de estado
beneficiarios = ["b1", "b2", "b3", "b4", "b5", "b6", ]
senhas = ["123", "456", "789", "abc", "def", "ghi"]

auth = 0 # -> controla se está logado
key_lyra = 0 # -> controla se está dentro do plugin Lyra


# Dados fixos do sistema (tuplas para evitar alteração acidental)
# Itens cosméticos
skins = ("Neymar 🇧🇷⚽", "Homem-Aranha 🕸", "Robô 🤖", "Cowboy 🤠", "General 🎖️")
tags = ("Guardião do coração 💓", "Maratonista 🏃🏼‍♂️", "Mestre do sono 🌙", "Arquiteto da vida 🌱", "Navegador da vitalidade 🧭")
# Feedback dinâmico do Buddy
frases = ("Se prevenir hoje é viver melhor amanhã. Tô contigo nessa jornada!", 
          "Subindo de nível! 🚀 Cada ação sua mostra que você tá criando um hábito saudável. Continua assim que o resultado vem!", 
          "Olha o nível desse cuidado! 🔥 Você já tá à frente da maioria quando o assunto é saúde preventiva. Isso é disciplina!", 
          "Vi que você realizou um check-up! Isso aí! Check-ups ajudam a identificar problemas antes mesmo dos sintomas aparecerem. Prevenir é sempre o melhor caminho!", 
          "Boa! Consulta agendada! Só esse passo já mostra que você tá cuidando de si. O acompanhamento médico faz toda diferença!", 
          "Exame recebido! Manter seus dados atualizados ajuda a acompanhar sua saúde com mais precisão. Você tá jogando no modo profissional!",
          "Mandou bem buscando informação! Entender sua saúde é um dos maiores passos pra cuidar dela de verdade.", 
          "Dia perfeito! 🏆 Você cuidou da sua saúde como um verdadeiro pro. É isso que gera resultado!", 
          "Quase lá! 🔥 Você tá muito perto de um dia perfeito. Só mais um esforço!", 
          "Já deu o primeiro passo! 💪 Melhor fazer pouco do que não fazer nada. Bora evoluir!", 
          "Hoje não foi o melhor dia, né? Mas relaxa, o importante é não parar. Amanhã é outra chance!", 
          "Agora sim, é tois! ⚽ Com esse cuidado e toque de bola, já dá pra jogar na seleção com ousadia e saúde! 🇧🇷", 
          "Com grandes poderes vêm grandes responsabilidades… e você tá cuidando da sua saúde como um herói! 🕸", 
          "Upgrade realizado. 🤖 Precisão, consistência e disciplina — você está quase um robô da s.a.ú.d.e.", 
          "Yeehaw! 🤠 No controle da própria saúde, sem depender da sorte. Isso que é atitude!", 
          "General no comando! 🎖️ Disciplina e estratégia são tudo quando o assunto é saúde. Missão sendo cumprida!", 
          "E aí, meu Guardião do Coração! 💓 Cuidar do coração reduz muito os riscos de doenças cardiovasculares. Você tá fazendo a escolha certa!", 
          "Olha o ritmo! 🏃🏼‍♂️ Movimento é vida. Seu corpo agradece cada passo que você dá!", 
          "Mestre do sono na área! 🌙 Dormir bem regula o corpo inteiro — energia, humor e até imunidade!", 
          "Construindo uma vida saudável, passo a passo! 🌱 Pequenas escolhas constroem grandes resultados.", 
          "Rumo certo! 🧭 Você tá guiando sua saúde na direção certa. Consistência é tudo!")

# Lista mutável usada para armazenar a frase atual do Buddy
fala = [frases[0]]

# Metas diárias definidas pelo sistema
meta_agua = 2
meta_sono = 8
meta_caminhada = 4

#variável para alternar submenus
rodagem = 0

# Preços dos cosméticos
preco_skin = 500
preco_tag = 1000

# Estrutura principal de dados dos usuários / Armazena progresso, inventário, nível, moeda e customizações
buddys = {
    "b1": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0},
    "b2": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0},
    "b3": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0},
    "b4": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0},
    "b5": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0},
    "b6": {"lyrium": 0, "skin": None, "tag": None, "inventario_s": [], "inventario_t": [], "level": 1, "progresso": 0}
}

# -------- FUNÇÕES ---------

# Verifica se o usuário atingiu progresso suficiente para subir de nível / Reseta o progresso (mantendo excedente) / Atualiza a frase do buddy conforme o nível
def subir_nivel(u: dict, fb: list) -> str:
    if u["progresso"] >= 10:
        u["progresso"] = u["progresso"] - 10
        u["level"] = u["level"]+1
        fb[0] = frases[1]
        if u["level"] > 4:
            fb[0] = frases[2]
        return "Parabéns, buddy subiu de nível!"

#Ações Care Plus -> recompensa
# Incrementam progresso e recompensa o usuário com Lyrium / Atualiza a frase do Buddy de acordo com a ação realizada
def realizar_checkup(u: dict, fb: list) -> str:
    u["progresso"] = u["progresso"] + 1
    u["lyrium"] = u["lyrium"] + (30 * u["level"])
    fb[0] = frases[3]
    return f"Você ganhou {30 * u['level']} Lyrium!"

def agendar_consulta(u: dict, fb: list) -> str:
    u["progresso"] = u["progresso"] + 1
    u["lyrium"] = u["lyrium"] + (20 * u["level"])
    fb[0] = frases[4]
    return f"Você ganhou {20 * u['level']} Lyrium!"

def upload_exame(u: dict, fb: list) -> str:
    u["progresso"] = u["progresso"] + 1
    u["lyrium"] = u["lyrium"] + (100 * u["level"])
    fb[0] = frases[5]
    return f"Você ganhou {100 * u['level']} Lyrium!"

def ler_recomendacao(u: dict, fb: list) -> str:
    u["progresso"] = u["progresso"] + 1
    u["lyrium"] = u["lyrium"] + (10 * u["level"])
    fb[0] = frases[6]
    return f"Você ganhou {10 * u['level']} Lyrium!"

# Verifica quantas metas diárias foram atingidas (0 à 3) / Retorna a quantidade de metas concluídas
def bater_metas(a: int, c: int, s: int) -> int:
    m = 0
    if a >= meta_agua:
        m = m +1
    if c >= meta_caminhada:
        m = m +1
    if s >= meta_sono:
        m = m +1
    return m

# Ação Lyra -> recompensa
# Calcula recompensa baseada no número de metas concluídas / Atualiza progresso, Lyrium e feedback do Buddy / Retorna quantidade de Lyrium ganho
def pontos_metas(m: int, u: dict, fb: list) -> int:
    if m == 3:
        u["progresso"] = u["progresso"] + 3
        u["lyrium"] = u["lyrium"] + (40 * u["level"])
        exibir = (40 * u["level"])
        fb[0] = frases[7]
    elif m == 2:
        u["progresso"] = u["progresso"] + 2
        u["lyrium"] = u["lyrium"] + (30 * u["level"])
        exibir = (30 * u["level"])
        fb[0] = frases[8]
    elif m == 1:
        u["progresso"] = u["progresso"] + 1
        u["lyrium"] = u["lyrium"] + (20 * u["level"])
        exibir = (20 * u["level"])
        fb[0] = frases[9]
    else:
        u["lyrium"] = u["lyrium"] + (10 * u["level"])
        exibir = (10 * u["level"])
        fb[0] = frases[10]
    return exibir

#Equipamento de cosméticos
#Permitem equipar skins/tags do inventário do usuário logado / validam entrada (somente números válidos)
def equipar_skin(e: str, l1: dict) -> str:
    if e.isdigit():
        if int(e) == 0:
            return ""
        elif int(e) <= int(len(l1["inventario_s"])):
            l1["skin"] = l1["inventario_s"][int(e)-1]
            return "Skin equipada com sucesso!"
        else:
            return "Não foi possível equipar skin. Tente novamente!"
    else:
        return "Não foi possível equipar skin. Tente novamente!"

def equipar_tag(e: str, l1: dict) -> str:
    if e.isdigit():
        if int(e) == 0:
            return ""
        elif int(e) <= int(len(l1["inventario_t"])):
            l1["tag"] = l1["inventario_t"][int(e)-1]
            return "Tag equipada com sucesso!"
        else:
            return "Não foi possível equipar tag. Tente novamente!"
    else:
        return "Não foi possível equipar tag. Tente novamente!"

#Compra de cosméticos
# Realiza compra de itens da loja / Verifica saldo, duplicidade e validade da escolha / Atualiza inventário, saldo e feedback do buddy
def comprar_skin(c: str, l1: dict, fb: list) -> str:
    if c.isdigit():
        if int(c) == 0:
            return ""
        elif l1["lyrium"] < preco_skin: 
            return "Lyrium insuficiente!"
        elif int(c) <= len(skins):
            if skins[int(c)-1] in l1["inventario_s"]:
                return "Essa skin já foi adquirida. Tente outra!"
            else:
                l1["inventario_s"].append(skins[int(c)-1])
                l1["lyrium"] = l1["lyrium"] - preco_skin
                fb[0] = frases[int(c)+10]
                return "Skin adquirida com sucesso!"
        else:
            return "Não foi possível comprar skin. Tente novamente!"
    else:
        return "Não foi possível comprar skin. Tente novamente!"

def comprar_tag(c: str, l1: dict, fb: list) -> str:
    if c.isdigit():
        if int(c) == 0:
            return ""
        elif l1["lyrium"] < preco_tag: 
            return "Lyrium insuficiente!"
        elif int(c) <= len(tags):
            if tags[int(c)-1] in l1["inventario_t"]:
                return "Essa tag já foi adquirida. Tente outra!"
            else:
                l1["inventario_t"].append(tags[int(c)-1])
                l1["lyrium"] = l1["lyrium"] - preco_tag
                fb[0] = frases[int(c)+15]
                return "Tag adquirida com sucesso!"
        else:
            return "Não foi possível comprar tag. Tente novamente!"
    else:
        return "Não foi possível comprar tag. Tente novamente!"


# ------- PROCEDIMENTO ------

def enumerar(l: list | tuple) -> None:
    if not l:
        print("Ainda não há itens.")
    else:
        for ind, elem in enumerate(l):
            print(f"{ind+1} -> {elem}")


# ------- PRINCIPAL -------

# Loop principal da aplicação (simula execução contínua do sistema até "0")
while True:
    if auth == 0:
        print("""
        Autenticação - Care Plus
        
        1 - Login Care Plus
        2 - Esqueci minha senha
        0 - Sair do aplicativo
            
        """)
        opcao = input("Escolha: ")
        match opcao:
            case "0": #Encerra programa
                break
            case "1": # Menu de login / Valida usuário com base nas listas mockadas
                usuario = input("Digite seu nome de usuário: ")
                senha = input("Digite sua senha: ")
                for i in range(0, len(beneficiarios), 1):
                    if usuario == beneficiarios[i] and senha == senhas[i]:
                        auth = 1
                        usuario_logado = beneficiarios[i]
                        bv = f"\nBem-vindo, {beneficiarios[i]}!"
                        print("Usuário autenticado.")
                if auth == 0:
                    print("Usuário ou senha incorretas. Tente novamente!")
            case "2": # Menu de recuperação de senha / altera a senha com base na lista de beneficiários
                usuario = input("Digite seu nome de usuário: ")
                if usuario not in beneficiarios:
                    print("Beneficiário não encontrado. Tente novamente!")
                for i in range(0, len(beneficiarios), 1):
                    if usuario == beneficiarios[i]:
                        senhas[i] = input("Digite sua nova senha: ")
    else:
        if key_lyra == 0: # Simulação do app da Care Plus / permite ações de saúde, acesso à lyra e logout
            print(bv)
            print("""
            App Care Plus
            
            1 - Acessar Lyra
            2 - Realizar checkup
            3 - Agendar consulta
            4 - Upload exame
            5 - Ler recomendações
            0 - Logout
                
            """)
            opcao = input("Escolha: ")
            match opcao:
                case "0":
                    auth = 0
                    fala[0] = frases[0]
                case "1":
                    key_lyra = 1
                case "2":
                    print(realizar_checkup(buddys[usuario_logado], fala))
                    msg = subir_nivel(buddys[usuario_logado], fala)
                    if msg:
                        print(msg)
                case "3":
                    print(agendar_consulta(buddys[usuario_logado], fala))
                    msg = subir_nivel(buddys[usuario_logado], fala)
                    if msg:
                        print(msg)
                case "4":
                    print(upload_exame(buddys[usuario_logado], fala))
                    msg = subir_nivel(buddys[usuario_logado], fala)
                    if msg:
                        print(msg)
                case "5":
                    print(ler_recomendacao(buddys[usuario_logado], fala))
                    msg = subir_nivel(buddys[usuario_logado], fala)
                    if msg:
                        print(msg)
        else:
            # Menu principal - plugin Lyra / permite visualizar Buddy, registrar metas diárias, ir para submenus vestiário e loja
            print("""
            Lyra
            
            1 - Ver Buddy
            2 - Acessar vestiário
            3 - Metas diárias
            4 - Acessar loja
            0 - Sair da Lyra
                
            """)
            opcao = input("Escolha: ")
            match opcao:
                case "0": # Sai do plugin Lyra
                    key_lyra = 0
                case "1": # Visualização do Buddy / fala de feedback de ação, skin e tag equipadas, Lyrium possuido, nível e progresso atual do usuário logado
                    print(f"""
                    Buddy: "{fala[0]}"
                          
                    Skin: {buddys[usuario_logado]["skin"]}
                    Tag: {buddys[usuario_logado]["tag"]}
                    Lyrium: {buddys[usuario_logado]["lyrium"]}
                    level: {buddys[usuario_logado]["level"]}
                    progresso: {buddys[usuario_logado]["progresso"]}/10
                    """)
                    input("Digite algo para voltar: ")
                case "2": # Submenu para equipar skin e/ou tag / loop separado para navegação interna
                    rodagem = 1
                    while rodagem == 1:
                        print("""
                        Lyra - Vestiário
                              
                        1 - Equipar skin
                        2 - Equipar tag
                        0 - Voltar
                              
                        """)
                        opcao = input("Escolha: ")
                        match opcao:
                            case "0": # Sai do submenu vestiário
                                rodagem = 0
                            case "1": # Equipa skin ou retorna ao submenu
                                print("\nSuas skins")
                                enumerar(buddys[usuario_logado]["inventario_s"])
                                print("\n0 - Voltar\n")
                                equipar = input("Skin que quer equipar: ")
                                print(equipar_skin(equipar, buddys[usuario_logado]))
                            case "2": # Equipa tag ou retorna ao submenu
                                print("\nSuas tags")
                                enumerar(buddys[usuario_logado]["inventario_t"])
                                print("\n0 - Voltar\n")
                                equipar = input("tag que quer equipar: ")
                                print(equipar_tag(equipar, buddys[usuario_logado]))
                case "3": 
                    # Coleta dados do usuário (água, caminhada, sono)
                    agua = input("Água bebida (litros): ")
                    caminhada = input("Distância percorrida (Quilômetros): ")
                    sono = input("Tempo de sono (Horas): ")
                    if agua.isdigit() and caminhada.isdigit() and sono.isdigit():
                        agua = int(agua)
                        caminhada = int(caminhada)
                        sono = int(sono)
                        print(f"Hoje você concluiu {bater_metas(agua, caminhada, sono)}/3 metas")
                        print(f"Você ganhou {pontos_metas(bater_metas(agua, caminhada, sono), buddys[usuario_logado], fala)} lyrium!")
                        msg = subir_nivel(buddys[usuario_logado], fala)
                        if msg:
                            print(msg)
                    else:
                        print("Erro ao registrar metas diárias. Tente novamente! (Digite apenas números)")
                case "4": # Submenu para adquirir skins e/ou tags / loop separado para navegação interna
                    rodagem = 2
                    while rodagem == 2:
                        print("""
                        Lyra - loja
                            
                        1 - Comprar skins
                        2 - Comprar tags
                        0 - Voltar
                                
                        """)
                        opcao = input("Escolha: ")
                        match opcao:
                            case "0": # Sai do submenu loja
                                rodagem = 0
                            case "1": # Compra skin, retorna erro ou retorna ao submenu
                                print("\nSkins disponíveis - Preço: 500 Lyrium")
                                enumerar(skins)
                                print("\n0 - Voltar\n")
                                comprar = input("Skin que quer comprar: ")
                                print(comprar_skin(comprar, buddys[usuario_logado], fala))
                            case "2": # Compra tag, retorna erro ou retorna ao submenu
                                print("\nTags disponíveis - Preço: 1000 Lyrium")
                                enumerar(tags)
                                print("\n0 - Voltar\n")
                                comprar = input("Tag que quer comprar: ")
                                print(comprar_tag(comprar, buddys[usuario_logado], fala))
                    

# Não implementado / ideias futuras
'''
LYRA
concordar com lgpd
sincronizar com app de saude
ranking entre beneficiarios
'''