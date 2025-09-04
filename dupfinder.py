import argparse
import os
import sys

def encontrar_duplicatas(diretorio_raiz):
    """
    Varre um diretório e retorna um dicionário mapeando tamanhos de arquivos para uma lista de caminhos com aquele
    tamanho.
    """
    print(f"[+] Varrendo o diretório '{diretorio_raiz}'...")
    tamanho_dos_arquivos = {}

    for root, dirs, files in os.walk(diretorio_raiz):
        for filename in files:
            caminho_completo = os.path.join(root, filename)
            try:
                tamanho = os.stat(caminho_completo).st_size
                if tamanho in tamanho_dos_arquivos:
                    tamanho_dos_arquivos[tamanho].append(caminho_completo)
                else:
                    tamanho_dos_arquivos[tamanho] = [caminho_completo]
            
            except OSError:
                continue

    return tamanho_dos_arquivos

def main():
    """Função principal que controla o fluxo do programa."""
    parser = argparse.ArgumentParser(description="DupFinder - Encontra arquivos duplicados por exatidão de tamanho.")

    parser.add_argument('-d', '--diretorio', dest='diretorio_raiz', required=True, help='Diretório raiz para iniciar a varredura.')

    args = parser.parse_args()

    if not os.path.isdir(args.diretorio_raiz):
        print(f"[-] ERRO: O diretório '{args.diretorio_raiz}' não existe ou não é diretório.")
        sys.exit(1)

    mapa_de_tamanhos = encontrar_duplicatas(args.diretorio_raiz)

    print("\n--- Duplicatas Encontradas (por tamanho) ---")
    duplicatas_encontradas = False
    for tamanho, arquivos in mapa_de_tamanhos.items():
        if len(arquivos) > 1:
            duplicatas_encontradas = True
            print(f"\nTamanho: {tamanho} bytes")
            for arquivo in arquivos:
                print(f"  - {arquivo}")
    
    if not duplicatas_encontradas:
        print(f"\nNenhuma duplicata encontrada.")

if __name__ == '__main__':
    main()