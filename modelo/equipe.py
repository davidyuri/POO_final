"""Entidade que representa uma equipe."""

from __future__ import annotations
from modelo.excecoes import DadoInvalidoError

class Equipe:
    """Representa uma equipe participante de campeonatos."""

    def __init__(self, nome: str, sigla: str, cidade: str) -> None:
        self._nome = ""
        self._sigla = ""
        self._cidade = ""
        self.editar_dados(nome, sigla, cidade)

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def sigla(self) -> str:
        return self._sigla

    @property
    def cidade(self) -> str:
        return self._cidade

    def editar_dados(
        self,
        nome: str,
        sigla: str,
        cidade: str,
    ) -> None:
        nome = nome.strip()
        sigla = sigla.strip().upper()
        cidade = cidade.strip()

        if not nome:
            raise DadoInvalidoError("O nome da equipe não pode ficar vazio.")

        if not 2 <= len(sigla) <= 5:
            raise DadoInvalidoError("A sigla deve possuir entre 2 e 5 caracteres.")

        if not sigla.isalnum():
            raise DadoInvalidoError("A sigla deve conter apenas letras e números.")

        if not cidade:
            raise DadoInvalidoError("A cidade da equipe não pode ficar vazia.")

        self._nome = nome
        self._sigla = sigla
        self._cidade = cidade

    def __str__(self) -> str:
        return f"{self._nome} ({self._sigla}) - {self._cidade}"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Equipe):
            return NotImplemented

        return self._sigla.casefold() == outro._sigla.casefold()

    def __hash__(self) -> int:
        return hash(self._sigla.casefold())
