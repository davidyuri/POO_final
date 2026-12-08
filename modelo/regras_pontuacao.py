from abc import ABC, abstractmethod

from modelo.excecoes import PlacarInvalidoError


class RegraPontuacao(ABC):
    """Contrato abstrato para as regras de uma modalidade."""
    def __init__(self, modalidade:str) -> None:
        self._modalidade = modalidade

    @property
    def modalidade(self) -> str:
        return self._modalidade

    def __str__(self) -> str:
        return self._modalidade

    @abstractmethod
    def validar_placar(self, placar_a: int, placar_b: int) -> None:
        """Valida um placar segundo a modalidade."""

    @abstractmethod
    def pontos(self, placar_a: int, placar_b: int) -> tuple[int, int]:
        """Retorna os pontos conquistados pelas equipes A e B."""

    @abstractmethod
    def calcular_saldo(
        self,
        placar_a: int,
        placar_b: int,
    ) -> tuple[int, int]:
        """Retorna o saldo gerado para as equipes A e B."""

    @staticmethod
    def _validar_valores_basicos(
        placar_a: int,
        placar_b: int,
    ) -> None:
        if isinstance(placar_a, bool) or isinstance(placar_b, bool):
            raise PlacarInvalidoError(
                "Os valores do placar devem ser números inteiros."
            )

        if not isinstance(placar_a, int) or not isinstance(placar_b, int):
            raise PlacarInvalidoError(
                "Os valores do placar devem ser números inteiros."
            )

        if placar_a < 0 or placar_b < 0:
            raise PlacarInvalidoError(
                "O placar não pode possuir valores negativos."
            )


class PontuacaoFutebol(RegraPontuacao):
    """Pontuação do futebol: vitória 3, empate 1 e derrota 0."""

    def __init__(self) -> None:
        super().__init__("Futebol")

    def validar_placar(self, placar_a: int, placar_b: int) -> None:
        self._validar_valores_basicos(placar_a, placar_b)

    def pontos(self, placar_a: int, placar_b: int) -> tuple[int, int]:
        self.validar_placar(placar_a, placar_b)

        if placar_a > placar_b:
            return 3, 0

        if placar_b > placar_a:
            return 0, 3

        return 1, 1

    def calcular_saldo(
        self,
        placar_a: int,
        placar_b: int,
    ) -> tuple[int, int]:
        self.validar_placar(placar_a, placar_b)
        saldo_a = placar_a - placar_b
        return saldo_a, -saldo_a


class PontuacaoVolei(RegraPontuacao):
    """Pontuação do vôlei conforme o placar em sets."""

    def __init__(self) -> None:
        super().__init__("Vôlei")

    def validar_placar(self, placar_a: int, placar_b: int) -> None:
        self._validar_valores_basicos(placar_a, placar_b)

        placar_ordenado = sorted((placar_a, placar_b), reverse=True)

        if placar_ordenado[0] != 3:
            raise PlacarInvalidoError(
                "No vôlei, uma das equipes precisa vencer 3 sets."
            )

        if placar_ordenado[1] not in (0, 1, 2):
            raise PlacarInvalidoError(
                "O placar válido de vôlei deve ser 3x0, 3x1 ou 3x2."
            )

    def pontos(self, placar_a: int, placar_b: int) -> tuple[int, int]:
        self.validar_placar(placar_a, placar_b)

        vencedor_a = placar_a == 3
        perdedor_fez_dois_sets = min(placar_a, placar_b) == 2

        pontos_vencedor = 2 if perdedor_fez_dois_sets else 3
        pontos_perdedor = 1 if perdedor_fez_dois_sets else 0

        if vencedor_a:
            return pontos_vencedor, pontos_perdedor

        return pontos_perdedor, pontos_vencedor

    def calcular_saldo(
        self,
        placar_a: int,
        placar_b: int,
    ) -> tuple[int, int]:
        self.validar_placar(placar_a, placar_b)
        saldo_a = placar_a - placar_b
        return saldo_a, -saldo_a