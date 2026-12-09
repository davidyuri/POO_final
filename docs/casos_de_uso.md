# Casos de uso

## Diagrama de casos de uso

Ator único: o **Organizador** da liga, que opera o sistema.

![Diagrama de casos de uso](img/casos_de_uso.png)

```mermaid
flowchart LR
    ator["Organizador da liga"]

    subgraph sistema["Gerenciador de Campeonatos"]
        uc1(["F1 - Gerir equipes"])
        uc2(["F2 - Criar campeonato e inscrever equipes"])
        uc3(["F3 - Gerar tabela e editar data e hora"])
        uc4(["F4 - Registrar e corrigir placar"])
        uc5(["F5 - Consultar classificação"])
        uc6(["F6 - Consultar jogos"])
    end

    ator --- uc1
    ator --- uc2
    ator --- uc3
    ator --- uc4
    ator --- uc5
    ator --- uc6

    uc2 -.->|requer equipes de| uc1
    uc3 -.->|requer inscritos de| uc2
    uc4 -.->|requer jogos de| uc3
    uc5 -.->|lê placares de| uc4
    uc6 -.->|lê jogos de| uc3
```

Observação: o Mermaid não tem notação nativa de casos de uso, então o diagrama usa elipses (casos de uso) e linhas pontilhadas para as dependências entre eles. Exporte a imagem para `docs/img/casos_de_uso.png`.

---

## F1 — Gerir equipes

- **Ator:** Organizador.
- **Objetivo:** manter o cadastro de equipes (nome, sigla e cidade).
- **Pré-condições:** aplicação aberta, aba **Equipes** selecionada.

**Fluxo principal**

1. O organizador clica em **Incluir**.
2. O sistema abre o formulário com nome, sigla e cidade.
3. O organizador preenche os campos e confirma.
4. O sistema valida os dados, cadastra a equipe na liga e atualiza a tabela.
5. Para **editar**, o organizador seleciona a equipe, clica em **Editar**, altera os dados e confirma; o sistema valida e atualiza a tabela.
6. Para **excluir**, o organizador seleciona a equipe, clica em **Excluir** e confirma; o sistema remove a equipe e atualiza a tabela.

**Fluxos alternativos e de exceção**

- **A1 — Dado inválido** (nome ou cidade vazios, sigla fora de 2 a 5 caracteres ou com símbolos): o modelo lança `DadoInvalidoError`, a interface mostra a mensagem e reabre o formulário com o que foi digitado.
- **A2 — Sigla duplicada:** o modelo lança `EquipeDuplicadaError`; a interface mostra a mensagem e reabre o formulário.
- **A3 — Equipe inscrita em campeonato:** ao excluir, o modelo lança `EquipeEmUsoError`; a equipe permanece cadastrada.
- **A4 — Nenhuma equipe selecionada:** ao editar ou excluir, o sistema pede que o organizador selecione uma equipe.
- **A5 — Exclusão não confirmada:** nada é alterado.

---

## F2 — Criar campeonato e inscrever equipes

- **Ator:** Organizador.
- **Objetivo:** criar um campeonato de uma modalidade e definir quais equipes participam.
- **Pré-condições:** aba **Campeonatos** selecionada; para inscrever, deve haver equipes cadastradas (F1).

**Fluxo principal**

1. O organizador clica em **Novo campeonato**.
2. O sistema abre o formulário com nome e modalidade (Futebol ou Vôlei).
3. O organizador preenche e confirma.
4. O sistema cria o campeonato com a regra de pontuação da modalidade e o seleciona na lista.
5. O organizador escolhe uma equipe no combo e clica em **Inscrever equipe**.
6. O sistema inscreve a equipe e atualiza a lista e o status do campeonato.
7. Para **remover**, o organizador seleciona uma equipe inscrita e clica em **Remover equipe selecionada**.

**Fluxos alternativos e de exceção**

- **A1 — Nome vazio ou modalidade desconhecida:** o modelo lança `DadoInvalidoError`; a interface mostra a mensagem e reabre o formulário.
- **A2 — Equipe já inscrita:** o modelo lança `EquipeDuplicadaError`.
- **A3 — Tabela já gerada:** inscrever ou remover equipes lança `TabelaJaGeradaError`; a lista não muda.
- **A4 — Equipe não inscrita:** a remoção lança `EquipeNaoInscritaError`.
- **A5 — Nenhum campeonato ou nenhuma equipe selecionados:** o sistema pede a seleção.

---

## F3 — Gerar tabela e editar data e hora

- **Ator:** Organizador.
- **Objetivo:** montar os confrontos todos contra todos em turno único e definir quando cada jogo acontece.
- **Pré-condições:** campeonato criado com **pelo menos 3 equipes** inscritas e tabela ainda não gerada (para gerar); tabela já gerada (para editar datas).

**Fluxo principal**

1. Na aba **Jogos**, o organizador escolhe o campeonato.
2. O sistema informa que a tabela ainda não foi gerada e habilita o botão **Gerar tabela**.
3. O organizador clica em **Gerar tabela** e confirma o aviso de que as equipes não poderão mais ser alteradas.
4. O sistema cria uma partida para cada par de equipes (n × (n − 1) / 2 jogos) e as exibe com data "A definir".
5. O organizador seleciona um jogo, clica em **Editar data e hora**, informa a data e confirma.
6. O sistema atualiza a data na tabela.

**Fluxos alternativos e de exceção**

- **A1 — Menos de 3 equipes:** o modelo lança `EquipesInsuficientesError` e a tabela não é gerada.
- **A2 — Tabela já gerada:** o botão fica desabilitado; no modelo, uma nova geração lançaria `TabelaJaGeradaError`.
- **A3 — Geração não confirmada:** nada é alterado.
- **A4 — Nenhum jogo selecionado:** ao editar a data, o sistema pede a seleção.
- **A5 — Data inválida:** o modelo lança `DadoInvalidoError`.

---

## F4 — Registrar e corrigir placar

- **Ator:** Organizador.
- **Objetivo:** informar o resultado de um jogo e, se necessário, corrigi-lo.
- **Pré-condições:** tabela do campeonato gerada (F3).

**Fluxo principal**

1. Na aba **Jogos**, o organizador seleciona um jogo e clica em **Registrar / corrigir placar** (ou dá dois cliques no jogo).
2. O sistema abre o formulário com os placares do mandante e do visitante (preenchidos com o placar atual, se houver).
3. O organizador informa os valores e confirma.
4. O modelo valida o placar segundo a regra da modalidade e o registra; se o jogo já tinha placar, trata-se de uma correção.
5. O sistema marca o jogo como "Realizado" e atualiza a tabela. A classificação é recalculada na próxima consulta, pois é calculada a partir das partidas.

**Fluxos alternativos e de exceção**

- **A1 — Placar inválido para a modalidade** (valor não inteiro, negativo, empate no vôlei, ou diferente de 3x0, 3x1 e 3x2 no vôlei): o modelo lança `PlacarInvalidoError`; a interface mostra a mensagem e reabre o formulário.
- **A2 — Partida de outro campeonato ou correção sem placar prévio:** o modelo lança `PartidaInvalidaError`.
- **A3 — Nenhum jogo selecionado:** o sistema pede a seleção.
- **A4 — Operação cancelada:** nada é alterado.

---

## F5 — Consultar classificação

- **Ator:** Organizador.
- **Objetivo:** ver o ranking do campeonato.
- **Pré-condições:** campeonato criado.

**Fluxo principal**

1. Na aba **Classificação**, o organizador escolhe o campeonato.
2. O sistema calcula o ranking a partir das partidas realizadas, aplicando a regra de pontuação da modalidade.
3. O sistema exibe posição, equipe, pontos, jogos, vitórias, empates, derrotas e saldo, ordenados por pontos, vitórias, saldo e nome.

**Fluxos alternativos e de exceção**

- **A1 — Nenhum jogo realizado:** todas as equipes aparecem com zeros, em ordem alfabética.
- **A2 — Nenhum campeonato cadastrado:** o sistema orienta a criar um na aba Campeonatos.
- **A3 — Placar corrigido (F4):** na próxima consulta o ranking já reflete a correção.

---

## F6 — Consultar jogos

- **Ator:** Organizador.
- **Objetivo:** filtrar os jogos de um campeonato por equipe e por situação.
- **Pré-condições:** tabela do campeonato gerada (F3).

**Fluxo principal**

1. Na aba **Jogos**, o organizador escolhe o campeonato.
2. O organizador escolhe uma equipe e/ou uma situação (todos, realizados ou a realizar).
3. O sistema lista apenas os jogos que atendem aos filtros e informa quantos são exibidos.

**Fluxos alternativos e de exceção**

- **A1 — Nenhum jogo atende aos filtros:** a tabela fica vazia e o status mostra "Mostrando 0".
- **A2 — Tabela ainda não gerada:** o sistema informa que é preciso gerar a tabela.
