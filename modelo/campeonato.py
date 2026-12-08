"""Classe principal do domínio de campeonatos."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from modelo.equipe import Equipe
from modelo.excecoes import (
    EquipeDuplicadaError,
    EquipesInsuficientesError,
    TabelaJaGeradaError,
    DadoInvalidoError,
    EquipeNaoInscritaError,
    PartidaInvalidaError
)
from modelo.partida import Partida
from modelo.regras_pontuacao import RegraPontuacao

if TYPE_CHECKING:
    from modelo.classificacao import RegistroClassificacao


class Campeonato:
    """Campeonato de turno único com regra de pontuação injetada."""

    def __init__(
        self,
        nome: str,
        regra: RegraPontuacao,
    ) -> None:
        nome = nome.strip()

        if not nome:
            raise DadoInvalidoError("O nome do campeonato não pode ficar vazio.")

        self._nome = nome
        self._regra = regra
        self._equipes: list[Equipe] = []
        self._partidas: list[Partida] = []
        self._tabela_gerada = False

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def regra(self) -> RegraPontuacao:
        return self._regra

    @property
    def equipes(self) -> tuple[Equipe, ...]:
        return tuple(self._equipes)

    @property
    def partidas(self) -> tuple[Partida, ...]:
        return tuple(self._partidas)

    @property
    def tabela_gerada(self) -> bool:
        return self._tabela_gerada

    def inscrever_equipe(self, equipe: Equipe) -> None:
        self._verificar_tabela_nao_gerada()

        if equipe in self._equipes:
            raise EquipeDuplicadaError(
                f"A equipe {equipe.sigla} já está inscrita."
            )

        self._equipes.append(equipe)

    def remover_equipe(self, equipe: Equipe) -> None:
        self._verificar_tabela_nao_gerada()

        try:
            self._equipes.remove(equipe)
        except ValueError as erro:
            raise EquipeNaoInscritaError(
                "A equipe não está inscrita no campeonato."
            ) from erro

    def gerar_tabela(
        self,
        datas_horarios: list[datetime] | None = None,
    ) -> tuple[Partida, ...]:
        self._verificar_tabela_nao_gerada()

        if len(self._equipes) < 3:
            raise EquipesInsuficientesError(
                "São necessárias pelo menos 3 equipes."
            )

        quantidade_partidas = (
            len(self._equipes) * (len(self._equipes) - 1) // 2
        )

        if (
            datas_horarios is not None
            and len(datas_horarios) != quantidade_partidas
        ):
            raise DadoInvalidoError(
                "A quantidade de datas deve ser igual à quantidade "
                f"de partidas: {quantidade_partidas}."
            )

        novas_partidas: list[Partida] = []
        indice_data = 0

        for indice_mandante in range(len(self._equipes) - 1):
            for indice_visitante in range(
                indice_mandante + 1,
                len(self._equipes),
            ):
                data_hora = (
                    datas_horarios[indice_data]
                    if datas_horarios is not None
                    else None
                )

                novas_partidas.append(
                    Partida(
                        mandante=self._equipes[indice_mandante],
                        visitante=self._equipes[indice_visitante],
                        data_hora=data_hora,
                    )
                )
                indice_data += 1

        self._partidas = novas_partidas
        self._tabela_gerada = True
        return self.partidas

    def registrar_placar(
        self,
        partida: Partida,
        placar_a: int,
        placar_b: int,
    ) -> None:
        self._verificar_partida(partida)
        partida.registrar_placar(placar_a, placar_b, self._regra)

    def corrigir_placar(
        self,
        partida: Partida,
        placar_a: int,
        placar_b: int,
    ) -> None:
        self._verificar_partida(partida)
        partida.corrigir_placar(placar_a, placar_b, self._regra)

    def listar_partidas(
        self,
        equipe: Equipe | None = None,
        realizada: bool | None = None,
    ) -> list[Partida]:
        resultado = list(self._partidas)

        if equipe is not None:
            resultado = [
                partida
                for partida in resultado
                if equipe in (partida.mandante, partida.visitante)
            ]

        if realizada is not None:
            resultado = [
                partida
                for partida in resultado
                if partida.esta_realizada() is realizada
            ]

        return resultado

    def obter_classificacao(self) -> list[RegistroClassificacao]:
        from modelo.classificacao import Classificacao

        return Classificacao().obter_ranking(self)

    def _verificar_tabela_nao_gerada(self) -> None:
        if self._tabela_gerada:
            raise TabelaJaGeradaError(
                "Não é possível modificar as equipes após gerar a tabela."
            )

    def _verificar_partida(self, partida: Partida) -> None:
        if partida not in self._partidas:
            raise PartidaInvalidaError(
                "A partida não pertence a este campeonato."
            )

    def __str__(self) -> str:
        return (
            f"{self._nome} - {len(self._equipes)} equipes, "
            f"{len(self._partidas)} partidas"
        )
