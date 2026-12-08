"""Modelo de domínio do sistema de campeonatos."""

from modelo.campeonato import Campeonato
from modelo.classificacao import Classificacao, RegistroClassificacao
from modelo.equipe import Equipe
from modelo.excecoes import (
    CampeonatoError,
    DadoInvalidoError,
    EquipeDuplicadaError,
    EquipeEmUsoError,
    EquipeNaoInscritaError,
    EquipesInsuficientesError,
    PartidaInvalidaError,
    PlacarInvalidoError,
    TabelaJaGeradaError,
)
from modelo.liga import MODALIDADES, Liga
from modelo.partida import Partida
from modelo.regras_pontuacao import (
    PontuacaoFutebol,
    PontuacaoVolei,
    RegraPontuacao,
)

__all__ = [
    "Campeonato",
    "CampeonatoError",
    "Classificacao",
    "Equipe",
    "EquipeDuplicadaError",
    "EquipesInsuficientesError",
    "Partida",
    "PlacarInvalidoError",
    "PontuacaoFutebol",
    "PontuacaoVolei",
    "RegistroClassificacao",
    "RegraPontuacao",
    "TabelaJaGeradaError",
]

