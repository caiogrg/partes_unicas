# Partes Únicos: API e Letras Únicos

Sistema de jogos de reconstrução de dados (letras, palavras, números) feito para o Atendimento Educacional Especializado de alunos com deficiência visual, para o Dosvox. Este repositório traz a **API** do sistema e o **Letras Únicos** (com o seu Tema Livre) como exemplo de jogo construído sobre ela.

## A ideia

Todo jogo do sistema se apoia em cinco peças, que a API oferece: **Tema**, **Partida**, **Rodada**, **Menus** e **Ranking**. O jogo só implementa o que é dele (as regras de verificação e a forma de montar a rodada); a leitura de temas, os dois menus (partes e formados), o perfil, o save e o ranking vêm da API.

## Arquivos

| Arquivo | O que faz |
| --- | --- |
| `API.py` | Tema, Jogo (partida), Rodada, Perfil, Save e funções de apoio |
| `menus.py` | A tela de duas listas (partes e formados), busca incremental, menu interativo (F9) |
| `menu.py` | Menu simples, de uma lista |
| `ranking.py` | Ranking por jogador e tema |
| `sv.py` | Camada de interface no estilo do Scriptvox (`escreve`, `le`, `fala`, `toca`, `mensagem`) sobre o dvcs. Os jogos falam só com ela |
| `som.py` | Toca arquivos de som (MCI), usado pelo `sv.toca` |
| `teste_sv.py` | Teste interativo da camada `sv` |
| `carrega_letras.py` | Letras Únicos: tema, partida e rodada |
| `letras.py` | Letras Únicos: o fluxo do jogo |
| `livre.py` | Tema Livre do Letras (usa o dicionário) |
| `dvdic.py` | Leitura do dicionário do Dosvox |
| `partes_unicas.py` | Lançador do sistema: mostra como montar um jogo sobre a API (opções, perfil, ranking, `jogar`) e serve de modelo para outros jogos |
| `dvcs.py`, `_dvcs.pyd` | Biblioteca dvcs (interface do Dosvox em Python, de Thiago Seus), incluída aqui para o programa rodar |
| `dic/` | `diciona.dic`, `diciona.suf` e `diciona.exc`, do dicionário do Dosvox |

## Para rodar

- **Windows**, com **Python 3 de 32 bits**: o `_dvcs.pyd` é de 32 bits e não carrega em um Python de 64 bits.
- A biblioteca **dvcs** já está na pasta (`dvcs.py` e `_dvcs.pyd`); deixe-os ao lado dos programas.
- O Tema Livre lê o dicionário em `dic/`. Mantenha a pasta `dic` ao lado dos programas.
- Os sons ficam em uma pasta `som`, que não faz parte do repositório. Sem ela o jogo funciona, mas sem os efeitos sonoros.

## Criando outros jogos

A API foi pensada para isso: um jogo novo herda de `Tema`, `Jogo` e `Rodada`, define as suas regras de verificação e deixa a leitura de temas, os menus, o perfil, o save e o ranking por conta da API. Veja `carrega_letras.py` e `letras.py` como exemplo completo e `partes_unicas.py` como ponto de entrada. Os jogos que você criar sobre estes módulos podem ter a licença que você quiser.

## O programa completo

O Partes Únicos completo, com Números Únicos, Palavras Únicas e Monta Palavras, é distribuído compilado (quando publicado), com o manual do usuário. O código desses outros jogos não faz parte deste repositório, e alguns módulos auxiliares e ferramentas de desenvolvimento também não.

## Licença

Os arquivos `.py` deste repositório, exceto o `dvcs.py`, são software livre, sob a **GNU Lesser General Public License, versão 3** (veja `LICENSE`). Você pode usar estes módulos em programas com qualquer licença; alterações nos próprios módulos devem ser compartilhadas sob a mesma licença.

A biblioteca dvcs (`dvcs.py` e `_dvcs.pyd`) e o dicionário do Dosvox (`dic/`) têm donos e licenças próprios, e são incluídos aqui só para o exemplo rodar.

## Autor

Caio Gustavo Rodrigues Grizosto, professor de AEE (deficiência visual).