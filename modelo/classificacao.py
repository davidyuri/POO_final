"""Cálculo da classificação de um campeonato."""

from __future__ import annotations

import unicodedata
from typing import TYPE_CHECKING
from modelo.equipe import Equipe

if TYPE_CHECKING:
    from modelo.campeonato import Campeonato

from dataclasses import dataclass


@dataclass
class RegistroClassificacao:
    """Objeto de valor com o desempenho de uma equipe."""

    equipe: Equipe
    pontos: int = 0
    jogos: int = 0
    vitorias: int = 0
    empates: int = 0
    derrotas: int = 0
    saldo: int = 0
    pontos_pro: int = 0
    pontos_contra: int = 0

def _chave_alfabetica(nome:str) -> str:
    """Ordena sem considerar acentos nem maiusculas."""
    decomposto = unicodedata.normalize("NFD", nome)
    sem_acentos = "".join(c for c in decomposto if not unicodedata.combining(c))
    return sem_acentos.casefold()

class Classificacao:
    """Calcula a classificação a partir das partidas realizadas."""

    def calcular(
        self,
        campeonato: Campeonato,
    ) -> list[RegistroClassificacao]:
        registros = {
            equipe: RegistroClassificacao(equipe=equipe)
            for equipe in campeonato.equipes
        }

        for partida in campeonato.partidas:
            if not partida.esta_realizada():
                continue

            placar = partida.placar

            if placar is None:
                continue

            placar_a, placar_b = placar.mandante, placar.visitante

            registro_a = registros[partida.mandante]
            registro_b = registros[partida.visitante]

            pontos_a, pontos_b = campeonato.regra.pontos(
                placar_a,
                placar_b,
            )
            saldo_a, saldo_b = campeonato.regra.calcular_saldo(
                placar_a,
                placar_b,
            )

            registro_a.jogos += 1
            registro_b.jogos += 1
            registro_a.pontos += pontos_a
            registro_b.pontos += pontos_b
            registro_a.pontos_pro += placar_a
            registro_a.pontos_contra += placar_b
            registro_b.pontos_pro += placar_b
            registro_b.pontos_contra += placar_a
            registro_a.saldo += saldo_a
            registro_b.saldo += saldo_b

            if placar_a > placar_b:
                registro_a.vitorias += 1
                registro_b.derrotas += 1
            elif placar_b > placar_a:
                registro_b.vitorias += 1
                registro_a.derrotas += 1
            else:
                registro_a.empates += 1
                registro_b.empates += 1

        return self.ordenar_equipes(list(registros.values()))

    def ordenar_equipes(
        self,
        registros: list[RegistroClassificacao],
    ) -> list[RegistroClassificacao]:
        return sorted(
            registros,
            key=lambda registro: (
                -registro.pontos,
                -registro.vitorias,
                -registro.saldo,
                _chave_alfabetica(registro.equipe.nome),
            ),
        )


