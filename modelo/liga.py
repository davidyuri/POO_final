"""Raiz do domínio: cadastro de equipes e campeonatos."""

from __future__ import annotations

from modelo.campeonato import Campeonato
from modelo.equipe import Equipe
from modelo.excecoes import (
    DadoInvalidoError,
    EquipeDuplicadaError,
    EquipeEmUsoError
)
from modelo.regras_pontuacao import (
    PontuacaoFutebol,
    PontuacaoVolei,
    RegraPontuacao
)

MODALIDADES: dict[str, type[RegraPontuacao]] = {
    "Futebol": PontuacaoFutebol,
    "Vôlei": PontuacaoVolei
}

class Liga:
    """Agrega as equipes e compõe os campeonatos."""

    def __init__(self) -> None:
        self._equipes: list[Equipe] = []
        self._campeonatos: list[Campeonato] = []

    @property
    def equipes(self) -> tuple[Equipe, ...]:
        return tuple(self._equipes)

    @property
    def campeonatos(self) -> tuple[Campeonato, ...]:
        return tuple(self._campeonatos)

    def cadastrar_equipe(self, nome:str, sigla:str, cidade:str) -> None:
        equipe = Equipe(nome, sigla, cidade) #só pra validar
        if equipe in self._equipes:
            raise EquipeDuplicadaError(
                f"Já existe uma equipe com a sigla {equipe.sigla}."
            )
        self._equipes.append(equipe)
        return equipe

    def editar_equipe(self, equipe:Equipe, nome:str, sigla:str, cidade:str) -> None:
        candidata = Equipe(nome, sigla, cidade) #só pra validar
        if any(o is not equipe and o == candidata for o in self._equipes):
            raise EquipeDuplicadaError(
                f"Já existe uma equipe com a sigla {candidata.sigla}."
            )
        equipe.editar_dados(nome, sigla, cidade)

    def excluir_equipe(self, equipe:Equipe) -> None:
        if any(equipe in c.equipes for c in self._campeonatos):
            raise EquipeEmUsoError(
                f"A equipe está inscrita em um campeonato."
            )
        self._equipes.remove(equipe)

    def criar_campeonato(self, nome:str, modalidade:str) -> Campeonato:
        try:
            regra = MODALIDADES[modalidade]()
        except KeyError as erro:
            raise DadoInvalidoError(
                f"Modalidade desconhecida: {modalidade}."
            ) from erro
        campeonato = Campeonato(nome, regra)
        self._campeonatos.append(campeonato)
        return campeonato
