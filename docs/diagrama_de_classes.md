# Diagrama de classes

Este diagrama corresponde ao pacote `modelo/`, que não depende de PySide6.

![Diagrama de classes](img/diagrama_de_classes.png)

## Classes de domínio

```mermaid
classDiagram
    direction TB

    class RegraPontuacao {
        <<abstract>>
        -str _modalidade
        +modalidade() str
        +validar_placar(placar_a, placar_b)* None
        +pontos(placar_a, placar_b)* tuple~int,int~
        +calcular_saldo(placar_a, placar_b) tuple~int,int~
        #_validar_valores_basicos(placar_a, placar_b)$ None
    }
    class PontuacaoFutebol {
        +validar_placar(placar_a, placar_b) None
        +pontos(placar_a, placar_b) tuple~int,int~
    }
    class PontuacaoVolei {
        +validar_placar(placar_a, placar_b) None
        +pontos(placar_a, placar_b) tuple~int,int~
    }

    class Equipe {
        -str _nome
        -str _sigla
        -str _cidade
        +nome() str
        +sigla() str
        +cidade() str
        +editar_dados(nome, sigla, cidade) None
        +__str__() str
        +__eq__(outro) bool
        +__hash__() int
    }

    class Placar {
        <<dataclass frozen>>
        +int mandante
        +int visitante
        +__str__() str
    }

    class Partida {
        -Equipe _mandante
        -Equipe _visitante
        -datetime _data_hora
        -Placar _placar
        +mandante() Equipe
        +visitante() Equipe
        +data_hora() datetime
        +placar() Placar
        +esta_realizada() bool
        +registrar_placar(placar_mandante, placar_visitante, regra) None
        +corrigir_placar(placar_mandante, placar_visitante, regra) None
        +__str__() str
    }

    class Campeonato {
        -str _nome
        -RegraPontuacao _regra
        -list~Equipe~ _equipes
        -list~Partida~ _partidas
        -bool _tabela_gerada
        +nome() str
        +regra() RegraPontuacao
        +equipes() tuple~Equipe~
        +partidas() tuple~Partida~
        +tabela_gerada() bool
        +inscrever_equipe(equipe) None
        +remover_equipe(equipe) None
        +gerar_tabela(datas_horarios) tuple~Partida~
        +registrar_placar(partida, placar_a, placar_b) None
        +corrigir_placar(partida, placar_a, placar_b) None
        +listar_partidas(equipe, realizada) list~Partida~
        +__str__() str
    }

    class Classificacao {
        +calcular(campeonato) list~RegistroClassificacao~
        +ordenar_equipes(registros) list~RegistroClassificacao~
    }
    class RegistroClassificacao {
        <<dataclass>>
        +Equipe equipe
        +int pontos
        +int jogos
        +int vitorias
        +int empates
        +int derrotas
        +int saldo
        +int pontos_pro
        +int pontos_contra
    }

    class Liga {
        -list~Equipe~ _equipes
        -list~Campeonato~ _campeonatos
        +equipes() tuple~Equipe~
        +campeonatos() tuple~Campeonato~
        +cadastrar_equipe(nome, sigla, cidade) Equipe
        +editar_equipe(equipe, nome, sigla, cidade) None
        +excluir_equipe(equipe) None
        +criar_campeonato(nome, modalidade) Campeonato
    }

    RegraPontuacao <|-- PontuacaoFutebol
    RegraPontuacao <|-- PontuacaoVolei

    Liga "1" o-- "0..*" Equipe : agrega
    Liga "1" *-- "0..*" Campeonato : compõe
    Liga ..> RegraPontuacao : instancia pela modalidade
    Campeonato "1" o-- "0..*" Equipe : agrega
    Campeonato "1" *-- "0..*" Partida : compõe
    Campeonato "1" --> "1" RegraPontuacao : recebe (Strategy)
    Partida "1" --> "1" Equipe : mandante
    Partida "1" --> "1" Equipe : visitante
    Partida "1" *-- "0..1" Placar : compõe
    Classificacao ..> Campeonato : lê as partidas
    Classificacao ..> RegistroClassificacao : produz
    RegistroClassificacao "1" --> "1" Equipe
```

Legenda: `*` ao lado do método indica método abstrato; `$` indica método estático; `<<abstract>>` indica classe abstrata. Os atributos `_data_hora` e `_placar` de `Partida` podem ser `None` (jogo sem data ou sem placar).

## Hierarquia de exceções

![Hierarquia de exceções](img/hierarquia_de_excecoes.png)

```mermaid
classDiagram
    Exception <|-- CampeonatoError
    CampeonatoError <|-- EquipeDuplicadaError
    CampeonatoError <|-- EquipesInsuficientesError
    CampeonatoError <|-- PlacarInvalidoError
    CampeonatoError <|-- TabelaJaGeradaError
    CampeonatoError <|-- DadoInvalidoError
    CampeonatoError <|-- EquipeNaoInscritaError
    CampeonatoError <|-- PartidaInvalidaError
    CampeonatoError <|-- EquipeEmUsoError
```

| Exceção | Lançada quando |
|---|---|
| `EquipeDuplicadaError` | já existe equipe com a mesma sigla (na liga ou no campeonato) |
| `EquipesInsuficientesError` | a tabela é gerada com menos de 3 equipes |
| `PlacarInvalidoError` | o placar não atende às regras da modalidade |
| `TabelaJaGeradaError` | equipes são alteradas ou a tabela é gerada depois de já gerada |
| `DadoInvalidoError` | nome, sigla ou cidade inválidos, modalidade desconhecida, data ou quantidade de datas inválidas |
| `EquipeNaoInscritaError` | remoção de uma equipe que não está no campeonato |
| `PartidaInvalidaError` | partida contra si mesma, partida de outro campeonato ou correção sem placar prévio |
| `EquipeEmUsoError` | exclusão de uma equipe inscrita em algum campeonato |

## Relacionamentos e justificativas

| Relacionamento | Tipo | Multiplicidade | Justificativa |
|---|---|---|---|
| Liga → Equipe | Agregação | 1 para 0..* | A equipe existe independentemente de qualquer campeonato. |
| Liga → Campeonato | Composição | 1 para 0..* | O campeonato só existe dentro da liga. |
| Campeonato → Equipe | Agregação | 1 para 0..* | A mesma equipe pode disputar vários campeonatos. |
| Campeonato → Partida | Composição | 1 para 0..* | As partidas nascem da geração da tabela e não existem fora do campeonato. |
| Campeonato → RegraPontuacao | Associação (Strategy) | 1 para 1 | A regra é recebida pelo construtor e o campeonato não conhece a modalidade concreta. |
| Partida → Equipe | Associação | 1 para 1 (mandante) e 1 para 1 (visitante) | Cada partida envolve duas equipes distintas. |
| Partida → Placar | Composição | 1 para 0..1 | O placar é um objeto de valor imutável que só existe dentro da partida; é `None` enquanto o jogo não acontece. |
| Classificacao → Campeonato | Dependência | — | O ranking é calculado a partir das partidas realizadas, nunca armazenado. |
| Liga → RegraPontuacao | Dependência | — | A liga instancia a regra da modalidade escolhida pelo dicionário `MODALIDADES`, sem `if` nem `isinstance`. |

## Polimorfismo

A classe abstrata `RegraPontuacao` define o contrato. `PontuacaoFutebol` e `PontuacaoVolei` implementam `validar_placar` e `pontos` e chamam o construtor da base com `super()`. `Campeonato` e `Classificacao` usam apenas o contrato (`regra.validar_placar`, `regra.pontos`, `regra.calcular_saldo`), sem verificar o tipo da regra.
