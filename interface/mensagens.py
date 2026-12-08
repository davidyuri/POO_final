"""Mensagens de erro da interface."""

from PySide6.QtWidgets import QMessageBox, QWidget

from modelo import CampeonatoError


def mostrar_erro(pai: QWidget, erro: CampeonatoError) -> None:
    QMessageBox.warning(pai, "Operação não permitida", str(erro))