# ⚛️ Meu Primeiro Experimento de Computação Quântica

Este repositório contém o meu primeiro contato prático com a computação quântica utilizando **Python** e a biblioteca **Qiskit** da IBM. 

O objetivo deste projeto foi entender, na prática, o conceito de **Superposição Quântica** e como a probabilidade funciona dentro de um circuito quântico real (ou simulado).

## 🚀 O que este código faz?
O script `quantum_test.py` realiza as seguintes etapas:
1. Cria um circuito com **1 Qubit**.
2. Aplica uma **Porta Hadamard (H)**, colocando o qubit em um estado de superposição (50% de chance de ser 0 e 50% de chance de ser 1).
3. Realiza a medição do estado.
4. Executa o experimento 1024 vezes para gerar uma estatística de resultados.
5. Gera visualizações do circuito e um histograma dos resultados.

## 🛠️ Tecnologias Utilizadas
* Python 3.9+
* Qiskit (SDK de computação quântica)
* Qiskit Aer (Simulador quântico)
* Matplotlib (Visualização de dados)

## 📊 Resultados Obtidos
Ao rodar o experimento, obtive um resultado estatístico próximo de 50/50, confirmando que o qubit estava de fato em superposição antes da medição.
