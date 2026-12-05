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
