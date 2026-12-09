"""Aba de campeonatos: criação e inscrição de equipes (F2)."""

from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from interface.mensagens import mostrar_erro
from modelo import MODALIDADES, Campeonato, CampeonatoError, Liga


class DialogoCampeonato(QDialog):
    """Formulário para criar um campeonato (nome e modalidade)."""

    def __init__(self, pai: QWidget) -> None:
        super().__init__(pai)
        self.setWindowTitle("Novo campeonato")

        self._nome = QLineEdit()
        self._modalidade = QComboBox()
        self._modalidade.addItems(list(MODALIDADES))

        formulario = QFormLayout()
        formulario.addRow("Nome:", self._nome)
        formulario.addRow("Modalidade:", self._modalidade)

        botoes = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        botoes.accepted.connect(self.accept)
        botoes.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(formulario)
        layout.addWidget(botoes)

    def dados(self) -> tuple[str, str]:
        return self._nome.text(), self._modalidade.currentText()


class AbaCampeonatos(QWidget):
    """Cria campeonatos e gerencia as equipes inscritas em cada um."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga

        # Coluna da esquerda: lista de campeonatos
        self._lista = QListWidget()
        botao_novo = QPushButton("Novo campeonato")
        botao_novo.clicked.connect(self._novo)

        caixa_esquerda = QGroupBox("Campeonatos")
        layout_esquerda = QVBoxLayout(caixa_esquerda)
        layout_esquerda.addWidget(botao_novo)
        layout_esquerda.addWidget(self._lista)

        # Coluna da direita: equipes inscritas no campeonato selecionado
        self._rotulo_status = QLabel("Selecione um campeonato.")
        self._inscritas = QListWidget()
        self._combo_equipes = QComboBox()
        botao_inscrever = QPushButton("Inscrever equipe")
        botao_remover = QPushButton("Remover equipe selecionada")
        botao_inscrever.clicked.connect(self._inscrever)
        botao_remover.clicked.connect(self._remover)

        linha_inscrever = QHBoxLayout()
        linha_inscrever.addWidget(self._combo_equipes, 1)
        linha_inscrever.addWidget(botao_inscrever)

        caixa_direita = QGroupBox("Equipes inscritas")
        layout_direita = QVBoxLayout(caixa_direita)
        layout_direita.addWidget(self._rotulo_status)
        layout_direita.addWidget(self._inscritas)
        layout_direita.addLayout(linha_inscrever)
        layout_direita.addWidget(botao_remover)

        layout = QHBoxLayout(self)
        layout.addWidget(caixa_esquerda, 1)
        layout.addWidget(caixa_direita, 2)

        self._lista.currentRowChanged.connect(self._atualizar_inscritas)
        self.atualizar()

    def atualizar(self) -> None:
        self._combo_equipes.clear()
        for equipe in self._liga.equipes:
            self._combo_equipes.addItem(str(equipe))

        linha = self._lista.currentRow()
        self._lista.clear()
        campeonatos = self._liga.campeonatos
        for campeonato in campeonatos:
            self._lista.addItem(
                f"{campeonato.nome} ({campeonato.regra.modalidade})"
            )
        if campeonatos:
            self._lista.setCurrentRow(
                linha if 0 <= linha < len(campeonatos) else 0
            )

    def _campeonato_atual(self) -> Campeonato | None:
        linha = self._lista.currentRow()
        if linha < 0:
            return None
        return self._liga.campeonatos[linha]

    def _exigir_campeonato(self) -> Campeonato | None:
        campeonato = self._campeonato_atual()
        if campeonato is None:
            QMessageBox.information(
                self, "Seleção", "Selecione um campeonato na lista."
            )
        return campeonato

    def _atualizar_inscritas(self, _linha: int = -1) -> None:
        self._inscritas.clear()
        campeonato = self._campeonato_atual()
        if campeonato is None:
            self._rotulo_status.setText("Selecione um campeonato.")
            return

        for equipe in campeonato.equipes:
            self._inscritas.addItem(str(equipe))

        estado = "gerada" if campeonato.tabela_gerada else "não gerada"
        self._rotulo_status.setText(
            f"{campeonato.regra.modalidade} - "
            f"{len(campeonato.equipes)} equipes - tabela {estado}"
        )

    def _novo(self) -> None:
        dialogo = DialogoCampeonato(self)
        while dialogo.exec() == QDialog.DialogCode.Accepted:
            try:
                self._liga.criar_campeonato(*dialogo.dados())
            except CampeonatoError as erro:
                mostrar_erro(self, erro)
                continue
            self.atualizar()
            self._lista.setCurrentRow(len(self._liga.campeonatos) - 1)
            break

    def _inscrever(self) -> None:
        campeonato = self._exigir_campeonato()
        if campeonato is None:
            return

        indice = self._combo_equipes.currentIndex()
        if indice < 0:
            QMessageBox.information(
                self, "Equipes", "Não há equipes cadastradas."
            )
            return

        try:
            campeonato.inscrever_equipe(self._liga.equipes[indice])
        except CampeonatoError as erro:
            mostrar_erro(self, erro)
            return
        self._atualizar_inscritas()

    def _remover(self) -> None:
        campeonato = self._exigir_campeonato()
        if campeonato is None:
            return

        linha = self._inscritas.currentRow()
        if linha < 0:
            QMessageBox.information(
                self, "Seleção", "Selecione uma equipe inscrita."
            )
            return

        try:
            campeonato.remover_equipe(campeonato.equipes[linha])
        except CampeonatoError as erro:
            mostrar_erro(self, erro)
            return
        self._atualizar_inscritas()