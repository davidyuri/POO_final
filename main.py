"""Ponto de entrada da aplicação."""

import sys

from PySide6.QtWidgets import QApplication

from dados.carga_inicial import carregar_dados
from interface.janela_principal import JanelaPrincipal
from modelo import Liga


def main() -> int:
    liga = Liga()
    carregar_dados(liga)
    app = QApplication(sys.argv)
    janela = JanelaPrincipal(liga)
    janela.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())