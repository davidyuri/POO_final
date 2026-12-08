"""Entidades que representam uma partida e o seu placar."""

from dataclasses import dataclass
from datetime import datetime

from modelo.equipe import Equipe
from modelo.excecoes import DadoInvalidoError, PartidaInvalidaError
from modelo.regras_pontuacao import RegraPontuacao


@dataclass(frozen=True)
class Placar:
    """Objeto de valor imutável com o resultado de uma partida."""

    mandante: int
    visitante: int

    def __str__(self) -> str:
        return f"{self.mandante} x {self.visitante}"


class Partida:
    """Partida entre uma equipe mandante e uma visitante."""

    def __init__(
        self,
        mandante: Equipe,
        visitante: Equipe,
        data_hora: datetime | None = None,
    ) -> None:
        if mandante == visitante:
            raise PartidaInvalidaError(
                "Uma equipe não pode jogar contra si mesma."
            )

        self._mandante = mandante
        self._visitante = visitante
        self._data_hora: datetime | None = None
        self._placar: Placar | None = None
        self.data_hora = data_hora  # passa pela validação do setter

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
        if valor is not None and not isinstance(valor, datetime):
            raise DadoInvalidoError("A data e hora informadas são inválidas.")
        self._data_hora = valor

    @property
    def placar(self) -> Placar | None:
        return self._placar

    def esta_realizada(self) -> bool:
        return self._placar is not None

    def registrar_placar(
        self,
        placar_mandante: int,
        placar_visitante: int,
        regra: RegraPontuacao,
    ) -> None:
        regra.validar_placar(placar_mandante, placar_visitante)
        self._placar = Placar(placar_mandante, placar_visitante)

    def corrigir_placar(
        self,
        placar_mandante: int,
        placar_visitante: int,
        regra: RegraPontuacao,
    ) -> None:
        if self._placar is None:
            raise PartidaInvalidaError(
                "Não há placar registrado para corrigir."
            )
        self.registrar_placar(placar_mandante, placar_visitante, regra)

    def __str__(self) -> str:
        data = (
            self._data_hora.strftime("%d/%m/%Y %H:%M")
            if self._data_hora is not None
            else "data não definida"
        )

        if self._placar is None:
            return f"{self._mandante.sigla} x {self._visitante.sigla} - {data}"

        return (
            f"{self._mandante.sigla} {self._placar.mandante} x "
            f"{self._placar.visitante} {self._visitante.sigla} - {data}"
        )