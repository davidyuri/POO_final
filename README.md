# Gerenciador de Campeonatos

Aplicação desktop em Python e PySide6 que organiza campeonatos de uma liga amadora em turno único (todos contra todos). O sistema cadastra equipes, gera a tabela de jogos, registra e corrige placares e calcula a classificação, com regras de pontuação diferentes para cada modalidade (futebol e vôlei).

## Integrantes

- Izaias Rodrigues Dantas
- David Yuri Cunha da Silva
- Genildo Alves do Nascimento
- Antony Isaac de Oliveira Silva Dias

Disciplina: Programação Orientada a Objetos — TSI/IFRN
Professor: Higor Morais
Tema escolhido: Tema 8 — Campeonato

## Requisitos

- Python 3.10 ou superior (testado com Python 3.14)
- Git
- Sistema operacional em que foi testado: Windows 11 Home

## Instalação

1. Clone o repositório:

   ```
   git clone "https://github.com/davidyuri/POO_final.git"
   cd POO_Final/
   ```

2. Crie e ative o ambiente virtual:

   - Windows (CMD/PowerShell): `python -m venv .venv` e depois `.venv\Scripts\activate`
   - Windows (Git Bash): `python -m venv .venv` e depois `source .venv/Scripts/activate`
   - Linux/macOS: `python3 -m venv .venv` e depois `source .venv/bin/activate`

3. Instale as dependências:

   ```
   python -m pip install -r requirements.txt
   ```

## Execução

```
python main.py
```

O sistema abre já preenchido com dados de exemplo (equipes e dois campeonatos), definidos em `dados/carga_inicial.py`, para facilitar a demonstração.

Para ver o modelo funcionando sem nenhuma janela (requisito de modelo independente), execute:

```
python demo_console.py
```

## Funcionalidades

| ID | Funcionalidade | Situação (completa / parcial) |
| --- | --- | --- |
| F1 | Gestão de equipes (incluir, editar e excluir: nome, sigla e cidade) | completa |
| F2 | Campeonato (criar com nome e modalidade e inscrever equipes) | completa |
| F3 | Tabela de jogos (gerar confrontos todos contra todos e editar data e hora) | completa |
| F4 | Placar (registrar e corrigir o placar de um jogo) | completa |
| F5 | Classificação (pontos, jogos, vitórias, empates, derrotas e saldo) | completa |
| F6 | Consulta de jogos (filtrar por equipe e por situação) | completa |

## Estrutura do projeto

```
projeto-final/
├── main.py                  # ponto de entrada: cria a Liga, a janela e inicia o app
├── demo_console.py          # demonstração do modelo no console, sem PySide6
├── requirements.txt         # dependências (PySide6 com versão fixada)
├── README.md
├── .gitignore
├── modelo/                  # domínio: NÃO importa PySide6
│   ├── __init__.py                 
│   ├── excecoes.py          # hierarquia de exceções do projeto
│   ├── equipe.py            # Equipe
│   ├── regras_pontuacao.py  # RegraPontuacao (abstrata), PontuacaoFutebol, PontuacaoVolei
│   ├── partida.py           # Placar (dataclass) e Partida
│   ├── campeonato.py        # Campeonato
│   ├── classificacao.py     # Classificacao e RegistroClassificacao
│   └── liga.py              # Liga (equipes e campeonatos)
├── interface/               # PySide6: importa o modelo
│   ├── __init__.py             
│   ├── janela_principal.py  # janela com as abas
│   ├── aba_equipes.py       # F1
│   ├── aba_campeonatos.py   # F2
│   ├── aba_jogos.py         # F3, F4 e F6
│   ├── aba_classificacao.py # F5
│   ├── mensagens.py         # QMessageBox para as exceções do modelo
│   ├── selecao.py           # utilitário de seleção das tabelas
│   └── estilo.py            # folha de estilo (QSS)
├── dados/
│   ├── __init__.py
│   └── carga_inicial.py     # dados de exemplo
└── docs/
    ├── casos_de_uso.md
    ├── diagrama_de_classes.md
    └── img/                 # diagramas e capturas de tela
        ├── casos_de_uso.png
        ├── diagrama_de_classes.png
        ├── hierarquia_de_excecoes.png
        ├── tela_campeonatos.png
        ├── tela_classificacao.png
        ├── tela_equipes.png
        └── tela_jogos.png
```

A dependência vai em um único sentido: `interface` importa `modelo`, e `modelo` nunca importa `interface` nem PySide6.

## Documentação

- Casos de uso: [docs/casos_de_uso.md](docs/casos_de_uso.md)
- Diagrama de classes: [docs/diagrama_de_classes.md](docs/diagrama_de_classes.md)

## Capturas de tela

![Aba Equipes](docs/img/tela_equipes.png)

![Aba Campeonatos](docs/img/tela_campeonatos.png)

![Aba Jogos](docs/img/tela_jogos.png)

![Aba Classificação](docs/img/tela_classificacao.png)

## Decisões de modelagem

**Classe abstrata e polimorfismo.** `RegraPontuacao` é uma classe abstrata (`ABC`) com os métodos abstratos `validar_placar` e `pontos`. As subclasses `PontuacaoFutebol` e `PontuacaoVolei` implementam as regras de cada modalidade e reaproveitam o construtor com `super()`. O `Campeonato` recebe a regra pelo construtor (padrão Strategy) e a `Classificacao` chama `regra.pontos(...)` sem nenhum `if` ou `isinstance` por modalidade. Para incluir uma nova modalidade, basta criar uma subclasse e registrá-la em `MODALIDADES`. O cálculo do saldo é concreto na classe base, porque é igual em todas as modalidades.

**Relacionamentos.**

- `Liga` agrega `Equipe`: a equipe existe independentemente de qualquer campeonato.
- `Liga` compõe `Campeonato`: o campeonato só existe dentro da liga.
- `Campeonato` agrega `Equipe`: a mesma equipe pode disputar vários campeonatos.
- `Campeonato` compõe `Partida`: as partidas só existem dentro do campeonato e são criadas na geração da tabela.
- `Partida` compõe `Placar`, um objeto de valor imutável (`@dataclass(frozen=True)`).
- `Partida` se associa a duas `Equipe` (mandante e visitante).
- `Campeonato` se associa a uma `RegraPontuacao`, que recebe pelo construtor.
- `Classificacao` depende de `Campeonato`: a classificação é **calculada** a partir das partidas realizadas e nunca armazenada, então corrigir um placar recalcula o ranking automaticamente.

**Exceções.** A exceção-base `CampeonatoError` tem as derivadas `EquipeDuplicadaError`, `EquipesInsuficientesError`, `PlacarInvalidoError`, `TabelaJaGeradaError`, `DadoInvalidoError`, `EquipeNaoInscritaError`, `PartidaInvalidaError` e `EquipeEmUsoError`. O modelo as lança com `raise` (usando `raise ... from` ao traduzir outro erro) e a interface as trata com `QMessageBox`, sem encerrar a aplicação.

**Encapsulamento e valores.** Os atributos são protegidos (`_atributo`) e expostos por `@property`, com validação no construtor e nos setters. As coleções são expostas como `tuple` para que o código externo não altere a lista interna. `Equipe` define `__eq__` e `__hash__` pela sigla, e `Placar` e `RegistroClassificacao` são dataclasses.

**Desempate.** Pontos, vitórias, saldo e ordem alfabética do nome.

## Referências e uso de ferramentas

- PySide6 (Qt for Python): biblioteca de interface gráfica.
- Ferramentas de IA generativa (Claude, da Anthropic) foram usadas na revisão do modelo, no apoio à construção da interface e na redação da documentação. 

### Divisão do trabalho

- **David Yuri:** escreveu o modelo-base (`Equipe`, `Partida`,
  `Campeonato`, `Classificacao`, algumas exceções e as regras de pontuação).
- **Izaias Rodrigues Dantas:** revisão e correção do modelo-base (exceções de domínio, classe
  `Placar`, classe `Liga`), interface PySide6 (abas, formulários e alguns tratamentos de
  erros), dados de exemplo, documentação (README, casos de uso e diagrama de
  classes), configuração do ambiente e do repositório e testes da aplicação.

## Limitações conhecidas

- Os dados ficam apenas em memória: ao fechar o aplicativo, tudo volta aos dados de exemplo (não há banco de dados).
- Só existem as modalidades futebol e vôlei.
- As datas dos jogos não são validadas contra o passado nem contra conflitos de horário.
- Depois de gerada a tabela, não é possível inscrever nem remover equipes do campeonato, nem gerar a tabela novamente.
- Uma equipe inscrita em algum campeonato não pode ser excluída.
