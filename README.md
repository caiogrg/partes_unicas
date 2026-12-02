# Partes Únicas: API e Letras Únicas

Sistema de jogos de reconstrução de dados (letras, palavras, números) feito para o Atendimento Educacional Especializado de alunos com deficiência visual, para o Dosvox. Esta pasta traz a **API** do sistema e o **Letras Únicas** como exemplo de jogo construído sobre ela.

## A ideia

Todo jogo do sistema se apoia em cinco peças, que a API oferece: **Tema**, **Partida**, **Rodada**, **Menus** e **Ranking**. O jogo só implementa o que é dele (as regras de verificação e a forma de montar a rodada); a leitura de temas, os dois menus (partes e formados), o perfil, o save e o ranking vêm da API.

## Arquivos

| Arquivo | O que faz |
| --- | --- |
| `API.py` | Tema, Jogo (partida), Rodada, Perfil, Save e funções de apoio |
| `menus.py` | A tela de duas listas (partes e formados), busca incremental, menu interativo (F9) |
| `ranking.py` | Ranking por jogador e tema |
| `carrega_letras.py` | Letras Únicas: tema, partida e rodada |
| `letras.py` | Letras Únicas: o fluxo do jogo |
| `livre.py` | Tema Livre do Letras (usa o dicionário) |
| `dvdic.py` | Leitura do dicionário do Dosvox |
| `letras_exemplo.py` | Lançador do Letras sozinho: mostra como montar um jogo sobre a API (opções, perfil, ranking, `jogar`) e serve de modelo para outros jogos |
| `letras.pal` | Exemplo de arquivo de temas (`*Nome do tema` e os itens separados por vírgula) |

## Para rodar

- Python 3 no Windows, com a biblioteca **dvcs** (interface do Dosvox em Python, de Thiago Seus), que **não** está incluída aqui.
- O Tema Livre usa o dicionário do Dosvox (`diciona.dic`, `.suf`, `.exc`), que também **não** está incluído; coloque os arquivos na pasta `dic`, ao lado dos programas.
- Depois: `python letras_exemplo.py`

## Criando outros jogos

A API foi pensada para isso: um jogo novo herda de `Tema`, `Jogo` e `Rodada`, define as suas regras de verificação e deixa a leitura de temas, os menus, o perfil, o save e o ranking por conta da API. Veja `carrega_letras.py` e `letras.py` como exemplo completo, e `letras_exemplo.py` para o ponto de entrada. Os jogos que você criar sobre estes módulos podem ter a licença que você quiser.

## O programa completo

O Partes Únicos completo, com Números Únicos, Palavras Únicas e Monta Palavras, é distribuído compilado (quando publicado), com o manual do usuário. O código desses outros jogos não faz parte deste repositório.

## Licença

Os arquivos `.py` deste repositório são software livre, sob a **GNU Lesser General Public License, versão 3** (veja `COPYING.LESSER` e `COPYING`). Você pode usar estes módulos em programas com qualquer licença; alterações nos próprios módulos devem ser compartilhadas sob a mesma licença.

A biblioteca dvcs e o dicionário do Dosvox têm donos e licenças próprios e não fazem parte deste repositório.

## Autor

Caio Gustavo Rodrigues Grizosto, professor de AEE (deficiência visual).
