"""Módulo principal do jogo, incluindo funções auxiliares e o loop principal do programa."""

import sv, API, menus, letras, livre

# --- jogos opcionais: ficam fora da versão pública, e o lançador funciona sem eles ---
def faltou(erro, nome):
    """Aceita a falta do próprio módulo; se faltar outro que ele importa, é erro de verdade e segue."""
    if erro.name != nome: raise erro
# os imports ficam escritos um a um (e não por importlib) para o PyInstaller encontrá-los
try: import numeros
except ModuleNotFoundError as erro: faltou(erro, "numeros"); numeros = None
try: import palavras
except ModuleNotFoundError as erro: faltou(erro, "palavras"); palavras = None
try: import monta, monta_livre
except ModuleNotFoundError as erro: faltou(erro, "monta") if erro.name == "monta" else faltou(erro, "monta_livre"); monta = monta_livre = None

versao = "1.1"
JOGOS = {"n": numeros, "p": palavras, "l": letras, "m": monta}  # jogo -> módulo (None se não faz parte desta versão)
JOGOS_COM_PERFIL = {}  # jogo -> (chave no perfil, classe do perfil), só dos jogos presentes
if numeros: JOGOS_COM_PERFIL["n"] = ("numeros", numeros.Perfil)
if palavras: JOGOS_COM_PERFIL["p"] = ("palavras", API.Perfil)
JOGOS_COM_PERFIL["l"] = ("letras", API.Perfil)
if monta: JOGOS_COM_PERFIL["m"] = ("monta", monta.Perfil)

def perfil(qual):
    """Consulta (e permite alterar) o perfil do jogador no jogo."""
    if qual not in JOGOS_COM_PERFIL: return sv.escreve("Este jogo não guarda perfil.")
    sv.mensagem(som="nome", texto="Qual o seu nome?")
    nome = sv.le()
    if nome:
        jogo, classe = JOGOS_COM_PERFIL[qual]
        classe(nome).consulta(jogo)

def save(qual):
    """Consulta o save do jogador no jogo (só leitura: o que se altera é o perfil)."""
    sv.mensagem(som="nome", texto="Qual o seu nome?")
    nome = sv.le()
    if nome: API.Save(nome, JOGOS_COM_PERFIL[qual][0]).consulta()

def jogo(qual="?"):
    """Função principal do jogo, gerenciando a interação com o usuário e iniciando o loop de jogo."""
    sv.mensagem(som="nome", texto="Qual o seu nome?")
    nome = sv.le()
    if nome == "": return
    jogando = True
    while jogando:
        if qual == "n":
            meu_tema = numeros.Tema()
            meu_tema.config(nome, "numeros")
        elif qual == "p":
            meu_tema = palavras.Tema()
            meu_tema.config(nome, "palavras", livre=True)
        elif qual == "l":
            meu_tema = letras.Tema()
            meu_tema.config(nome, "letras", livre=True)
        elif qual == "m":
            meu_tema = monta.Tema()
            meu_tema.config(nome, "monta", livre=True)
        if meu_tema.cancelado:
            # Jogador apertou sv.ESC durante a dificuldade/nível: volta pro menu anterior
            # sem tentar carregar nem iniciar a partida.
            return

        # Carrega o tema e inicia o jogo.
        try:
            if qual in ("l", "m"):
                sv.mensagem(som="tema_livre", texto="Tecle l para tema livre ou outra tecla para "
                    "escolher um tema.")
                tecla = sv.le(tecla=True)
                if tecla.decode().lower() == "l":
                    meu_tema.livre = True
            meu_tema.carrega()
        except FileNotFoundError:
            sv.mensagem(som="arquivo_tema", texto="o arquivo do tema não foi encontrado.")
            return
        if not meu_tema.escolhido:
            return
        if qual == "n": numeros.jogar(meu_tema, nome)
        elif qual == "p": palavras.jogar(meu_tema, nome)
        elif qual == "l": letras.jogar(meu_tema, nome)
        elif qual == "m": monta.jogar(meu_tema, nome)

        sv.mensagem(som="novamente", texto="Quer jogar novamente?")
        resposta = sv.le(tecla=True).decode().lower()
        if resposta != "s":
            jogando = False
            sv.mensagem(som="tchau", texto="Foi muito bom jogar com você. Até a próxima!")
    return

def ajuda(qual="?"):
    if qual in ("l", "m"):  # o Letras e o Monta têm as instruções do jogo e as do tema livre
        sv.mensagem(som="instru_livre", texto="Tecle l para as instruções do tema livre, ou outra tecla "
            "para as do jogo.")
        if sv.le(tecla=True).decode("latin-1").lower() == "l": return (livre if qual == "l" else monta_livre).instr()
    if qual == "n": numeros.instr()
    elif qual == "p": palavras.instr()
    elif qual == "l": letras.instr()
    elif qual == "m": monta.instr()


def inicia(qual="?"):
    import ranking
    if qual == "n": sv.janela("Números Únicos")
    elif qual == "p": sv.janela("Palavras Únicas")
    elif qual == "l": sv.janela("Letras Únicas")
    elif qual == "m": sv.janela("Monta Palavras")
    while True:
        sv.mensagem(som="qual_opcao", texto="Qual sua opção?")
        resposta = sv.le(tecla=True)
        if resposta == sv.ESC: return
        resposta = resposta.decode().lower()
        if resposta not in "icpsj":
            opcoes = {"i": "i - Instruções do jogo", "c": "c - Consultar ranking", "p": "p - Consultar Perfil", "s": "s - Consultar Save", "j": "j - Jogar", "esc": "esc - Sair do jogo"}
            if qual not in JOGOS_COM_PERFIL: opcoes.pop("p")
            teclas = list(opcoes)
            opcao = menus.menu(list(opcoes.values()), "Escolha as opções com as setas e tecle enter", som="opções")
            resposta = teclas[opcao - 1] if opcao else ""
            if resposta == "esc": API.desiste()
        if resposta == "i": ajuda(qual)
        elif resposta == "c":
            if qual == "n": ranking.consulta(numeros.Tema(), "n")
            elif qual == "p": ranking.consulta(palavras.Tema(), "p")
            elif qual == "l": ranking.consulta(letras.Tema(), "l")
            elif qual == "m": ranking.consulta(letras.Tema(), "m")
        elif resposta == "j": jogo(qual)
        elif resposta == "p": perfil(qual)
        elif resposta == "s": save(qual)

#Programa principal
API.configuraDosvox(API.dir_troca()) # Configura o caminho no Dosvox.ini para o jogo

sv.inicia() # Ativa a síntese de voz
sv.pasta_som("som") # Pasta dos sons do jogo, ao lado da pasta dic
sv.fundo(sv.BLUE)
sv.toca("abertura")
sv.mensagem(som="entrada", texto="Seja muito bem vindo ao programa Partes Únicas, versão ", quebra=False)
sv.escreve(versao)
sv.fundo(sv.BLACK)
while True:
    sv.janela("Partes Únicas")
    sv.mensagem(som="qual_jogo", texto="Qual jogo deseja jogar?")
    resposta = sv.le(tecla=True)
    if resposta == sv.ESC:
        API.desiste()
        continue
    resposta = resposta.decode("latin-1").lower()
    if resposta not in "nplm":
        opcoes = ["n - Números Únicos", "p - Palavras únicas", "l - Letras Únicas", "m - Monta Palavras", "esc - Sair"]
        opcao = menus.menu(opcoes, "Escolha um jogo")
        if opcao == 1: resposta = "n"
        elif opcao == 2: resposta = "p"
        elif opcao == 3: resposta = "l"
        elif opcao == 4: resposta = "m"
        elif opcao == 5: API.desiste()
    if JOGOS.get(resposta, letras) is None:
        sv.escreve("Este jogo não faz parte desta versão.")
        continue
    try:
        inicia(resposta)
    except NotImplementedError:
        sv.termina("Jogo ainda não implementado!")