import json
import sys

def carregar_maquina(caminho_json):
    with open(caminho_json, 'r') as f:
        return json.load(f)

def carregar_fita(caminho_txt):
    with open(caminho_txt, 'r') as f:
        return list(f.read().strip())

def salvar_fita(caminho_saida, fita):
    with open(caminho_saida, 'w') as f:
        f.write(''.join(fita))

def executar(maquina, fita):
    estado = maquina['initial']
    pos = 0
    branco = maquina['white']
    transicoes = maquina['transitions']

    while True:
        simbolo = fita[pos] if pos < len(fita) else branco
        transicao = None

        for t in transicoes:
            if t['from'] == estado and t['read'] == simbolo:
                transicao = t
                break

        if transicao is None:
            break

        if pos >= len(fita):
            fita.append(branco)

        fita[pos] = transicao['write']
        estado = transicao['to']

        if transicao['dir'] == 'R':
            pos += 1
            if pos == len(fita):
                fita.append(branco)
        elif transicao['dir'] == 'L':
            pos = max(0, pos - 1)

    return estado in maquina['final']

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(1)

    arquivo_json = sys.argv[1]
    arquivo_entrada = sys.argv[2]

    maquina = carregar_maquina(arquivo_json)
    fita = carregar_fita(arquivo_entrada)

    aceita = executar(maquina, fita)

    salvar_fita('saida.txt', fita)

    print(1 if aceita else 0)
