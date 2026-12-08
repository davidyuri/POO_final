"""Entidade que representa uma partida."""

from datetime import datetime

from modelo.equipe import Equipe
from modelo.regras_pontuacao import RegraPontuacao
from excecoes import PartidaInvalidaError


class Partida:
    """Partida entre uma equipe mandante e uma visitante."""

    def __init__(
        self,
        mandante: Equipe,
        visitante: Equipe,
        data_hora: datetime | None = None,
    ) -> None:
        if mandante == visitante:
            raise PartidaInvalidaError("Uma equipe não pode jogar contra si mesma.")

        self._mandante = mandante
        self._visitante = visitante
        self._data_hora = data_hora
        self._placar_mandante: int | None = None
        self._placar_visitante: int | None = None
        self._realizada = False

    @property
    def mandante(self) -> Equipe:
        return self._mandante

    @property
    def visitante(self) -> Equipe:
        return self._visitante

    @property
    def data_hora(self) -> datetime | None:
        return self._data_hora

    @data_hora.setter
    def data_hora(self, valor: datetime | None) -> None:
        self._data_hora = valor

    @property
    def placar_mandante(self) -> int | None:
        return self._placar_mandante

    @property
    def placar_visitante(self) -> int | None:
        return self._placar_visitante

    @property
    def realizada(self) -> bool:
        return self._realizada

    def registrar_placar(
        self,
        placar_mandante: int,
        placar_visitante: int,
        regra: RegraPontuacao,
    ) -> None:
        regra.validar_placar(placar_mandante, placar_visitante)
        self._placar_mandante = placar_mandante
        self._placar_visitante = placar_visitante
        self._realizada = True

    def corrigir_placar(
        self,
        placar_mandante: int,
        placar_visitante: int,
        regra: RegraPontuacao,
    ) -> None:
        self.registrar_placar(
            placar_mandante,
            placar_visitante,
            regra,
        )

    def esta_realizada(self) -> bool:
        return self._realizada

    def __str__(self) -> str:
        data = (
            self._data_hora.strftime("%d/%m/%Y %H:%M")
            if self._data_hora is not None
            else "data não definida"
        )

        if not self._realizada:
            return (
                f"{self._mandante.sigla} x "
                f"{self._visitante.sigla} - {data}"
            )

        return (
            f"{self._mandante.sigla} "
            f"{self._placar_mandante} x "
            f"{self._placar_visitante} "
            f"{self._visitante.sigla} - {data}"
        )
