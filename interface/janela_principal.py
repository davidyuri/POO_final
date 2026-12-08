"""Janela principal da aplicação."""

from PySide6.QtWidgets import QMainWindow, QTabWidget

from interface.aba_equipes import AbaEquipes
from modelo import Liga


class JanelaPrincipal(QMainWindow):
    """Janela principal: recebe a Liga pelo construtor."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga
        self.setWindowTitle("Gerenciador de Campeonatos")
        self.resize(900, 600)

        self._abas = QTabWidget()
        self._abas.addTab(AbaEquipes(liga), "Equipes")
        self.setCentralWidget(self._abas)