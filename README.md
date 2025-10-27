# Simulador de Máquina de Turing

Este projeto implementa um **simulador de Máquina de Turing** genérico em Python. O comportamento da máquina é definido por um arquivo `.json`, e a fita de entrada é lida de um arquivo `.txt`.

---

##  Estrutura de Arquivos

```
turing_simulator.py
duplo.json
igualdade.json
entrada.txt
```

---

##  Como Executar

###  Crie o arquivo de entrada

No arquivo `entrada.txt`, coloque a fita inicial. Exemplo:

```
aabb
```

---

###  Escolha a máquina de Turing

Você pode usar:

* `duplo.json` → máquina que reconhece cadeias com o dobro de símbolos `a` e `b`.
* `igualdade.json` → máquina que compara duas cadeias separadas por `#` e verifica se são iguais.

---

###  Execute o simulador

No terminal, execute:

```bash
python turing_simulator.py duplo.json entrada.txt
```

ou

```bash
python turing_simulator.py igualdade.json entrada.txt
```

---

###  Saída do Programa

* O programa cria um arquivo `saida.txt` com o conteúdo final da fita.
* No terminal, exibe:

  * `1` → se a fita foi **aceita**.
  * `0` → se a fita foi **rejeitada**.

---

##  Exemplo de Execução

**Entrada:**

```
aabb
```

**Comando:**

```bash
python turing_simulator.py duplo.json entrada.txt
```

**Saída no terminal:**

```
1
```

**Arquivo `saida.txt`:**

```
AABBB_
```

---

##  Observações

* Todos os arquivos devem estar no mesmo diretório.
* O arquivo `saida.txt` é gerado automaticamente.
* O simulador lê as instruções de transição conforme a especificação no arquivo `.json` e executa até atingir um estado final ou não haver transições possíveis.

---

**Autor:** Trabalho individual de implementação de Máquina de Turing em Python.
