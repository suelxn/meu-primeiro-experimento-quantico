from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)
print("Desenhando o circuito...")
qc.draw(output='mpl')
plt.title("Meu Primeiro Circuito Quântico")
plt.show()
simulador = AerSimulator()
resultado = simulador.run(qc, shots=1024).result()
contagem = resultado.get_counts()

print("\nResultados (Estatística):")
print(contagem)

from qiskit.visualization import plot_histogram
plot_histogram(contagem)
plt.show()