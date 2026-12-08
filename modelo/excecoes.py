"""Exceções de domínio do sistema de campeonatos."""


class CampeonatoError(Exception):
    """Exceção-base do sistema de campeonatos."""


class EquipeDuplicadaError(CampeonatoError):
    """Lançada quando uma equipe já está inscrita no campeonato."""


class EquipesInsuficientesError(CampeonatoError):
    """Lançada quando não há equipes suficientes para gerar a tabela."""


class PlacarInvalidoError(CampeonatoError):
    """Lançada quando um placar não atende às regras da modalidade."""


class TabelaJaGeradaError(CampeonatoError):
    """Lançada ao tentar modificar equipes após gerar a tabela."""

class DadoInvalidoError(CampeonatoError):
    """Dado de entrada inválido (nome vazio, sigla inválida, datas)."""

class EquipeNaoInscritaError(CampeonatoError):
    """Lançada ao remover uma equipe que não está no campeonato"""

class PartidaInvalidaError(CampeonatoError):
    """Lançada para partida inválida ou de outro campeonato."""

class EquipeEmUsoError(CampeonatoError):
    """Lançada ao excluir uma equipe inscrita em algum campeonato."""