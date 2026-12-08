"""Aba de gerenciamento de equipes (F1)."""

from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from interface.mensagens import mostrar_erro
from modelo import CampeonatoError, Equipe, Liga


class DialogoEquipe(QDialog):
    """Formulário para incluir ou editar uma equipe."""

    def __init__(self, pai: QWidget, equipe: Equipe | None = None) -> None:
        super().__init__(pai)
        self.setWindowTitle("Editar equipe" if equipe else "Nova equipe")

        self._nome = QLineEdit(equipe.nome if equipe else "")
        self._sigla = QLineEdit(equipe.sigla if equipe else "")
        self._cidade = QLineEdit(equipe.cidade if equipe else "")
        self._sigla.setMaxLength(5)

        formulario = QFormLayout()
        formulario.addRow("Nome:", self._nome)
        formulario.addRow("Sigla (2 a 5):", self._sigla)
        formulario.addRow("Cidade:", self._cidade)

        botoes = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        botoes.accepted.connect(self.accept)
        botoes.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(formulario)
        layout.addWidget(botoes)

    def dados(self) -> tuple[str, str, str]:
        return (
            self._nome.text(),
            self._sigla.text(),
            self._cidade.text(),
        )


class AbaEquipes(QWidget):
    """Lista as equipes da liga e permite incluir, editar e excluir."""

    def __init__(self, liga: Liga) -> None:
        super().__init__()
        self._liga = liga

        self._tabela = QTableWidget(0, 3)
        self._tabela.setHorizontalHeaderLabels(["Nome", "Sigla", "Cidade"])
        self._tabela.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )
        self._tabela.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )
        self._tabela.horizontalHeader().setStretchLastSection(True)

        botao_incluir = QPushButton("Incluir")
        botao_editar = QPushButton("Editar")
        botao_excluir = QPushButton("Excluir")
        botao_incluir.clicked.connect(self._incluir)
        botao_editar.clicked.connect(self._editar)
        botao_excluir.clicked.connect(self._excluir)

        botoes = QHBoxLayout()
        botoes.addWidget(botao_incluir)
        botoes.addWidget(botao_editar)
        botoes.addWidget(botao_excluir)
        botoes.addStretch()

        layout = QVBoxLayout(self)
        layout.addLayout(botoes)
        layout.addWidget(self._tabela)

        self.atualizar()

    def atualizar(self) -> None:
        equipes = self._liga.equipes
        self._tabela.setRowCount(len(equipes))
        for linha, equipe in enumerate(equipes):
            textos = (equipe.nome, equipe.sigla, equipe.cidade)
            for coluna, texto in enumerate(textos):
                self._tabela.setItem(linha, coluna, QTableWidgetItem(texto))

    def _equipe_selecionada(self) -> Equipe | None:
        linha = self._tabela.currentRow()
        if linha < 0:
            QMessageBox.information(
                self, "Seleção", "Selecione uma equipe na tabela."
            )
            return None
        return self._liga.equipes[linha]

    def _incluir(self) -> None:
        dialogo = DialogoEquipe(self)
        while dialogo.exec() == QDialog.DialogCode.Accepted:
            try:
                self._liga.cadastrar_equipe(*dialogo.dados())
            except CampeonatoError as erro:
                mostrar_erro(self, erro)
                continue
            self.atualizar()
            break

    def _editar(self) -> None:
        equipe = self._equipe_selecionada()
        if equipe is None:
            return

        dialogo = DialogoEquipe(self, equipe)
        while dialogo.exec() == QDialog.DialogCode.Accepted:
            try:
                self._liga.editar_equipe(equipe, *dialogo.dados())
            except CampeonatoError as erro:
                mostrar_erro(self, erro)
                continue
            self.atualizar()
            break

    def _excluir(self) -> None:
        equipe = self._equipe_selecionada()
        if equipe is None:
            return

        resposta = QMessageBox.question(
            self, "Excluir equipe", f"Excluir {equipe}?"
        )
        if resposta != QMessageBox.StandardButton.Yes:
            return

        try:
            self._liga.excluir_equipe(equipe)
        except CampeonatoError as erro:
            mostrar_erro(self, erro)
            return
        self.atualizar()