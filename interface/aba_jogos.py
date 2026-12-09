"""Aba de jogos: tabela, datas, placares e filtros (F3, F4 e F6)."""

from datetime import datetime

from PySide6.QtCore import QDate, QDateTime, Qt, QTime
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDateTimeEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from interface.mensagens import mostrar_erro
from modelo import Campeonato, CampeonatoError, Equipe, Liga, Partida


def _caixa_botoes(dialogo: QDialog) -> QDialogButtonBox:
    botoes = QDialogButtonBox(
        QDialogButtonBox.StandardButton.Ok
        | QDialogButtonBox.StandardButton.Cancel
    )
    botoes.accepted.connect(dialogo.accept)
    botoes.rejected.connect(dialogo.reject)
    return botoes


class DialogoPlacar(QDialog):
    """Formulário para registrar ou corrigir o placar de uma partida."""

    def __init__(self, pai: QWidget, partida: Partida) -> None:
        super().__init__(pai)
        self.setWindowTitle("Placar da partida")

        self._mandante = QSpinBox()
        self._visitante = QSpinBox()
        for campo in (self._mandante, self._visitante):
            campo.setRange(0, 99)

        atual = partida.placar
        if atual is not None:
            self._mandante.setValue(atual.mandante)
            self._visitante.setValue(atual.visitante)

        formulario = QFormLayout()
        formulario.addRow(f"{partida.mandante.nome} (mandante):", self._mandante)
        formulario.addRow(f"{partida.visitante.nome} (visitante):", self._visitante)

        layout = QVBoxLayout(self)
        layout.addLayout(formulario)
        layout.addWidget(_caixa_botoes(self))

    def valores(self) -> tuple[int, int]:
        return self._mandante.value(), self._visitante.value()


class DialogoDataHora(QDialog):
    """Formulário para informar ou editar a data e a hora de um jogo."""

    def __init__(self, pai: QWidget, partida: Partida) -> None:
        super().__init__(pai)
        self.setWindowTitle("Data e hora do jogo")

        atual = partida.data_hora
        if atual is None:
            inicial = QDateTime.currentDateTime()
        else:
            inicial = QDateTime(
                QDate(atual.year, atual.month, atual.day),
                QTime(atual.hour, atual.minute),
            )

        self._campo = QDateTimeEdit(inicial)
        self._campo.setCalendarPopup(True)
        self._campo.setDisplayFormat("dd/MM/yyyy HH:mm")

        formulario = QFormLayout()
        formulario.addRow(
            f"{partida.mandante.sigla} x {partida.visitante.sigla}:",
            self._campo,
        )

        layout = QVBoxLayout(self)
        layout.addLayout(formulario)
        layout.addWidget(_caixa_botoes(self))

    def valor(self) -> datetime:
        data = self._campo.dateTime().date()
        hora = self._campo.dateTime().time()
        return datetime(
            data.year(), data.month(), data.day(), hora.hour(), hora.minute()
        )


class AbaJogos(QWidget):
    """Gera a tabela, edita datas, registra placares e filtra os jogos."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga
        self._partidas_exibidas: list[Partida] = []
        self._carregando = False

        self._combo_campeonato = QComboBox()
        self._combo_equipe = QComboBox()
        self._combo_situacao = QComboBox()
        self._combo_situacao.addItems(
            ["Todos os jogos", "Realizados", "A realizar"]
        )

        self._botao_gerar = QPushButton("Gerar tabela")
        botao_placar = QPushButton("Registrar / corrigir placar")
        botao_data = QPushButton("Editar data e hora")
        self._botao_gerar.clicked.connect(self._gerar_tabela)
        botao_placar.clicked.connect(self._registrar_placar)
        botao_data.clicked.connect(self._editar_data)

        self._tabela = QTableWidget(0, 5)
        self._tabela.setHorizontalHeaderLabels(
            ["Data e hora", "Mandante", "Placar", "Visitante", "Situação"]
        )
        self._tabela.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self._tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self._tabela.setAlternatingRowColors(True)
        self._tabela.verticalHeader().setVisible(False)
        self._tabela.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self._tabela.itemDoubleClicked.connect(
            lambda _item: self._registrar_placar()
        )

        self._rotulo_status = QLabel()
        self._rotulo_status.setObjectName("status")

        topo = QHBoxLayout()
        topo.addWidget(QLabel("Campeonato:"))
        topo.addWidget(self._combo_campeonato, 2)
        topo.addWidget(self._botao_gerar)

        filtros = QHBoxLayout()
        filtros.addWidget(QLabel("Equipe:"))
        filtros.addWidget(self._combo_equipe, 1)
        filtros.addWidget(QLabel("Situação:"))
        filtros.addWidget(self._combo_situacao, 1)

        acoes = QHBoxLayout()
        acoes.addWidget(botao_placar)
        acoes.addWidget(botao_data)
        acoes.addStretch()

        layout = QVBoxLayout(self)
        layout.addLayout(topo)
        layout.addLayout(filtros)
        layout.addWidget(self._tabela)
        layout.addWidget(self._rotulo_status)
        layout.addLayout(acoes)

        self._combo_campeonato.currentIndexChanged.connect(
            self._trocar_campeonato
        )
        self._combo_equipe.currentIndexChanged.connect(self._atualizar_tabela)
        self._combo_situacao.currentIndexChanged.connect(
            self._atualizar_tabela
        )

        self.atualizar()

    # ---------- leitura do estado da tela ----------

    def _campeonato_atual(self) -> Campeonato | None:
        indice = self._combo_campeonato.currentIndex()
        campeonatos = self._liga.campeonatos
        if 0 <= indice < len(campeonatos):
            return campeonatos[indice]
        return None

    def _equipe_filtrada(self) -> Equipe | None:
        campeonato = self._campeonato_atual()
        indice = self._combo_equipe.currentIndex()
        if campeonato is None or indice <= 0:
            return None
        if indice - 1 >= len(campeonato.equipes):
            return None
        return campeonato.equipes[indice - 1]

    def _situacao_filtrada(self) -> bool | None:
        return (None, True, False)[self._combo_situacao.currentIndex()]

    def _partida_selecionada(self) -> Partida | None:
        linha = self._tabela.currentRow()
        if linha < 0 or linha >= len(self._partidas_exibidas):
            QMessageBox.information(
                self, "Seleção", "Selecione uma partida na tabela."
            )
            return None
        return self._partidas_exibidas[linha]

    # ---------- atualização ----------

    def atualizar(self) -> None:
        self._carregando = True
        indice = self._combo_campeonato.currentIndex()
        self._combo_campeonato.clear()
        campeonatos = self._liga.campeonatos
        for campeonato in campeonatos:
            self._combo_campeonato.addItem(
                f"{campeonato.nome} ({campeonato.regra.modalidade})"
            )
        if campeonatos:
            self._combo_campeonato.setCurrentIndex(
                indice if 0 <= indice < len(campeonatos) else 0
            )
        self._carregando = False
        self._carregar_filtro_equipes()
        self._atualizar_tabela()

    def _carregar_filtro_equipes(self) -> None:
        self._carregando = True
        self._combo_equipe.clear()
        self._combo_equipe.addItem("Todas as equipes")
        campeonato = self._campeonato_atual()
        if campeonato is not None:
            for equipe in campeonato.equipes:
                self._combo_equipe.addItem(equipe.nome)
        self._carregando = False

    def _trocar_campeonato(self, _indice: int = -1) -> None:
        if self._carregando:
            return
        self._carregar_filtro_equipes()
        self._atualizar_tabela()

    def _atualizar_tabela(self, _indice: int = -1) -> None:
        if self._carregando:
            return

        self._tabela.setRowCount(0)
        self._partidas_exibidas = []
        campeonato = self._campeonato_atual()

        if campeonato is None:
            self._botao_gerar.setEnabled(False)
            self._rotulo_status.setText(
                "Crie um campeonato na aba Campeonatos."
            )
            return

        self._botao_gerar.setEnabled(not campeonato.tabela_gerada)

        if not campeonato.tabela_gerada:
            self._rotulo_status.setText(
                f"Tabela ainda não gerada: {len(campeonato.equipes)} equipes "
                "inscritas (mínimo de 3). Clique em Gerar tabela."
            )
            return

        partidas = campeonato.listar_partidas(
            self._equipe_filtrada(), self._situacao_filtrada()
        )
        self._partidas_exibidas = partidas
        self._tabela.setRowCount(len(partidas))

        for linha, partida in enumerate(partidas):
            data = (
                partida.data_hora.strftime("%d/%m/%Y %H:%M")
                if partida.data_hora is not None
                else "A definir"
            )
            placar = (
                str(partida.placar) if partida.placar is not None else "-"
            )
            situacao = (
                "Realizado" if partida.esta_realizada() else "A realizar"
            )
            valores = (
                data,
                partida.mandante.nome,
                placar,
                partida.visitante.nome,
                situacao,
            )
            for coluna, texto in enumerate(valores):
                item = QTableWidgetItem(texto)
                if coluna in (0, 2, 4):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self._tabela.setItem(linha, coluna, item)

        total = len(campeonato.partidas)
        realizados = len(campeonato.listar_partidas(realizada=True))
        self._rotulo_status.setText(
            f"{total} jogos no campeonato, {realizados} realizados. "
            f"Mostrando {len(partidas)}. Dois cliques em um jogo abrem o placar."
        )

    # ---------- ações ----------

    def _gerar_tabela(self) -> None:
        campeonato = self._campeonato_atual()
        if campeonato is None:
            return

        resposta = QMessageBox.question(
            self,
            "Gerar tabela",
            "Depois de gerada, não será possível inscrever nem remover "
            "equipes. Continuar?",
        )
        if resposta != QMessageBox.StandardButton.Yes:
            return

        try:
            campeonato.gerar_tabela()
        except CampeonatoError as erro:
            mostrar_erro(self, erro)
            return

        self._carregar_filtro_equipes()
        self._atualizar_tabela()

    def _registrar_placar(self) -> None:
        campeonato = self._campeonato_atual()
        partida = self._partida_selecionada()
        if campeonato is None or partida is None:
            return

        dialogo = DialogoPlacar(self, partida)
        while dialogo.exec() == QDialog.DialogCode.Accepted:
            placar_a, placar_b = dialogo.valores()
            try:
                if partida.esta_realizada():
                    campeonato.corrigir_placar(partida, placar_a, placar_b)
                else:
                    campeonato.registrar_placar(partida, placar_a, placar_b)
            except CampeonatoError as erro:
                mostrar_erro(self, erro)
                continue
            self._atualizar_tabela()
            break

    def _editar_data(self) -> None:
        partida = self._partida_selecionada()
        if partida is None:
            return

        dialogo = DialogoDataHora(self, partida)
        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            partida.data_hora = dialogo.valor()
        except CampeonatoError as erro:
            mostrar_erro(self, erro)
            return
        self._atualizar_tabela()