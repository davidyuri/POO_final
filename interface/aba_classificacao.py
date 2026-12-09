"""Aba de classificação do campeonato (F5)."""

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from modelo import Campeonato, Classificacao, Liga

COLUNAS = ["Pos", "Equipe", "Pts", "J", "V", "E", "D", "Saldo"]


class AbaClassificacao(QWidget):
    """Exibe o ranking calculado a partir das partidas realizadas."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga
        self._carregando = False

        self._combo = QComboBox()
        self._combo.currentIndexChanged.connect(self._atualizar_tabela)

        self._rotulo = QLabel()
        self._rotulo.setObjectName("status")

        self._tabela = QTableWidget(0, len(COLUNAS))
        self._tabela.setHorizontalHeaderLabels(COLUNAS)
        self._tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self._tabela.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self._tabela.setAlternatingRowColors(True)
        self._tabela.verticalHeader().setVisible(False)
        cabecalho = self._tabela.horizontalHeader()
        cabecalho.setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        cabecalho.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        topo = QHBoxLayout()
        topo.addWidget(QLabel("Campeonato:"))
        topo.addWidget(self._combo, 1)

        layout = QVBoxLayout(self)
        layout.addLayout(topo)
        layout.addWidget(self._tabela)
        layout.addWidget(self._rotulo)

        self.atualizar()

    def atualizar(self) -> None:
        self._carregando = True
        indice = self._combo.currentIndex()
        self._combo.clear()
        campeonatos = self._liga.campeonatos
        for campeonato in campeonatos:
            self._combo.addItem(
                f"{campeonato.nome} ({campeonato.regra.modalidade})"
            )
        if campeonatos:
            self._combo.setCurrentIndex(
                indice if 0 <= indice < len(campeonatos) else 0
            )
        self._carregando = False
        self._atualizar_tabela()

    def _campeonato_atual(self) -> Campeonato | None:
        indice = self._combo.currentIndex()
        campeonatos = self._liga.campeonatos
        if 0 <= indice < len(campeonatos):
            return campeonatos[indice]
        return None

    def _atualizar_tabela(self, _indice: int = -1) -> None:
        if self._carregando:
            return

        self._tabela.setRowCount(0)
        campeonato = self._campeonato_atual()
        if campeonato is None:
            self._rotulo.setText("Crie um campeonato na aba Campeonatos.")
            return

        registros = Classificacao().calcular(campeonato)
        self._tabela.setRowCount(len(registros))

        for linha, registro in enumerate(registros):
            saldo = f"{registro.saldo:+d}" if registro.saldo else "0"
            valores = (
                str(linha + 1),
                registro.equipe.nome,
                str(registro.pontos),
                str(registro.jogos),
                str(registro.vitorias),
                str(registro.empates),
                str(registro.derrotas),
                saldo,
            )
            lider = linha == 0 and registro.jogos > 0
            for coluna, texto in enumerate(valores):
                item = QTableWidgetItem(texto)
                if coluna != 1:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if lider:
                    fonte = item.font()
                    fonte.setBold(True)
                    item.setFont(fonte)
                    item.setBackground(QColor("#fef3c7"))
                self._tabela.setItem(linha, coluna, item)

        realizadas = len(campeonato.listar_partidas(realizada=True))
        self._rotulo.setText(
            f"Calculada a partir de {realizadas} partidas realizadas. "
            "Desempate: pontos, vitórias, saldo e nome."
        )