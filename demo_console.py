"""Demonstração do modelo do sistema de campeonatos."""

from datetime import datetime

from modelo import (
    Campeonato,
    CampeonatoError,
    Equipe,
    PontuacaoFutebol,
    Classificacao
)


def exibir_classificacao(campeonato: Campeonato) -> None:
    print("\nCLASSIFICAÇÃO")
    print(
        f"{'POS':<5}{'EQUIPE':<20}{'PTS':>5}{'J':>5}"
        f"{'V':>5}{'E':>5}{'D':>5}{'SG':>5}"
    )

    for posicao, registro in enumerate(
        Classificacao().calcular(campeonato),
        start=1,
    ):
        print(
            f"{posicao:<5}"
            f"{registro.equipe.nome:<20}"
            f"{registro.pontos:>5}"
            f"{registro.jogos:>5}"
            f"{registro.vitorias:>5}"
            f"{registro.empates:>5}"
            f"{registro.derrotas:>5}"
            f"{registro.saldo:>5}"
        )


def main() -> None:
    try:
        campeonato = Campeonato(
            nome="Copa Municipal",
            regra=PontuacaoFutebol(),
        )

        campeonato.inscrever_equipe(
            Equipe("Águias", "AGU", "Natal")
        )
        campeonato.inscrever_equipe(
            Equipe("Leões", "LEO", "Mossoró")
        )
        campeonato.inscrever_equipe(
            Equipe("Tubarões", "TUB", "Caicó")
        )
        campeonato.inscrever_equipe(
            Equipe("Falcões", "FAL", "Currais Novos")
        )

        datas = [
            datetime(2026, 12, 5, 14, 0),
            datetime(2026, 12, 5, 16, 0),
            datetime(2026, 12, 6, 14, 0),
            datetime(2026, 12, 6, 16, 0),
            datetime(2026, 12, 7, 14, 0),
            datetime(2026, 12, 7, 16, 0),
        ]

        partidas = campeonato.gerar_tabela(datas)

        campeonato.registrar_placar(partidas[0], 2, 0)
        campeonato.registrar_placar(partidas[1], 1, 1)
        campeonato.registrar_placar(partidas[2], 3, 2)
        campeonato.registrar_placar(partidas[3], 0, 1)
        campeonato.registrar_placar(partidas[4], 2, 2)
        campeonato.registrar_placar(partidas[5], 1, 0)

        print(campeonato)
        print("\nPARTIDAS")

        for partida in campeonato.listar_partidas():
            print(partida)

        exibir_classificacao(campeonato)

    except CampeonatoError as erro:
        print(f"Erro de negócio: {erro}")
    except ValueError as erro:
        print(f"Dados inválidos: {erro}")


if __name__ == "__main__":
    main()
