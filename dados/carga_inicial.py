"""Dados de exemplo para demonstracao e correção."""

from datetime import datetime, timedelta

from modelo import liga

PRIMEIRO_JOGO = datetime(2026, 12, 12, 14, 0)

def carregar_dados(liga:liga) -> None:
    """Preenche a liga com equipes e campeonatos de exemplo"""

    aguias = liga.cadastrar_equipe("Águias", "AGU", "Natal")
    leoes = liga.cadastrar_equipe("Leões", "LEO", "Mossoró")
    tubaroes = liga.cadastrar_equipe("Tubarões", "TUB", "Caicó")
    falcoes = liga.cadastrar_equipe("Falcões", "FAL", "Currais Novos")
    pumas = liga.cadastrar_equipe("Pumas", "PUM", "Parnamirim")
    tigres = liga.cadastrar_equipe("Tigres", "TIG", "Macaíba")

    _criar_copa_de_futebol(liga, [aguias, leoes, tubaroes, falcoes])
    _criar_torneio_de_volei(liga, [pumas, tigres, aguias])

def _criar_copa_de_futebol(liga: liga, equipes: list) -> None:
    copa = liga.criar_campeonato("Copa Municipal", "Futebol")

    for equipe in equipes:
        copa.inscrever_equipe(equipes)

    #4 equipes -> 6 partidas
    datas = [PRIMEIRO_JOGO + timedelta(hours=2 * i) for i in range (6)]
    partidas = copa.gerar_tabela(datas)

    placares = [(2, 0), (1, 1), (3, 2), (0, 1), (2, 2)]
    for partida, (mandante, visitante) in zip(partidas, placares):
        copa.registrar_placar(partida, mandante, visitante)
    #a ultima partida fica aberta de maneira proposital para registrar ao vivo

def _criar_torneio_de_volei(liga:liga, equipes:list) -> None:
    """Campeonato só com inscritos, para gerar a tabela ao vivo."""
    torneio = liga.criar_campeonato("Torneio de Vôlei", "Vôlei")

    for equipe in equipes:
        torneio.inscrever_equipe(equipe)
    #tabela não gerada: dá para demonstrar F3 e o erro de tabela já gerada