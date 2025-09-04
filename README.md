# DupFinder - Localizador de Arquivos Duplicados por Tamanho

`DupFinder` é uma ferramenta de linha de comando (CLI) desenvolvida em Python que varre um diretório e seus subdiretórios em busca de arquivos potencialmente duplicados. A verificação é feita comparando os tamanhos dos arquivos, um método eficiente para uma primeira análise de duplicatas.

Este projeto é um exercício prático focado no uso do módulo `os` do Python para interação com o sistema de arquivos, utilizando `os.walk` para a varredura recursiva e `os.stat` para obter metadados dos arquivos.

## Funcionalidades

* Varre recursivamente uma árvore de diretórios a partir de um ponto de partida especificado.
* Identifica todos os arquivos que possuem tamanhos idênticos.
* Agrupa os caminhos dos arquivos potencialmente duplicados.
* Exibe um relatório claro dos grupos de arquivos com o mesmo tamanho.

## Requisitos

* Python 3.10+

Nenhuma biblioteca externa é necessária.

## Instalação e Preparação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/devcyber-th/DupFinder.git](https://github.com/devcyber-th/DupFinder.git)
    ```

2.  **Navegue até a pasta do projeto:**
    ```bash
    cd DupFinder
    ```

3.  **Crie e ative um ambiente virtual:**
    ```bash
    # Cria o ambiente
    python -m venv venv

    # Ativa o ambiente (Windows)
    .\venv\Scripts\activate

    # Ativa o ambiente (Linux/macOS)
    source venv/bin/activate
    ```

## Como Usar

Para usar a ferramenta, especifique o diretório que você deseja escanear com a flag `-d` ou `--diretorio`.

```bash
python dupfinder.py --diretorio /caminho/para/sua/pasta
```

**Saída de Exemplo:**

```
[*] Varrendo o diretório '/caminho/para/sua/pasta'...

--- Duplicatas Encontradas (por tamanho) ---

Tamanho: 1024 bytes
  - /caminho/para/sua/pasta/relatorio.txt
  - /caminho/para/sua