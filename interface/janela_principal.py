"""Janela principal da aplicação."""

from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from interface.aba_campeonatos import AbaCampeonatos
from interface.aba_classificacao import AbaClassificacao
from interface.aba_equipes import AbaEquipes
from interface.aba_jogos import AbaJogos
from interface.estilo import ESTILO
from modelo import Liga


class JanelaPrincipal(QMainWindow):
    """Janela principal: recebe a Liga pelo construtor."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga
        self.setWindowTitle("Gerenciador de Campeonatos")
        self.resize(1000, 650)
        self.setStyleSheet(ESTILO)

        self._telas = [
            AbaEquipes(liga),
            AbaCampeonatos(liga),
            AbaJogos(liga),
            AbaClassificacao(liga),
        ]
        titulos = ["Equipes", "Campeonatos", "Jogos", "Classificação"]

        self._abas = QTabWidget()
        for tela, titulo in zip(self._telas, titulos):
            self._abas.addTab(tela, titulo)
        self._abas.currentChanged.connect(self._atualizar_aba)

        titulo_janela = QLabel("Gerenciador de Campeonatos")
        titulo_janela.setObjectName("titulo")
        subtitulo = QLabel("Equipes, tabela de jogos, placares e classificação")
        subtitulo.setObjectName("status")

        corpo = QWidget()
        layout = QVBoxLayout(corpo)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.addWidget(titulo_janela)
        layout.addWidget(subtitulo)
        layout.addWidget(self._abas)
        self.setCentralWidget(corpo)

        self._atualizar_barra()

    def _atualizar_aba(self, indice: int) -> None:
        self._telas[indice].atualizar()
        self._atualizar_barra()

    def _atualizar_barra(self) -> None:
        self.statusBar().showMessage(
            f"{len(self._liga.equipes)} equipes · "
            f"{len(self._liga.campeonatos)} campeonatos"
        )