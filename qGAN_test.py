import numpy as np
from qiskit import QuantumCircuit
import matplotlib.pyplot as plt

from qGAN_tools import get_generator_circuit


if __name__ == '__main__':

    nqubits = 4  # Number of qubits in the circuit
    k = 1        # Number of layers (each layer is nqubit CZ gates and nqubit Ry gates)
    params = np.zeros((k, nqubits)) # k lists of 0, each with length nqubits

    generator = get_generator_circuit(nqubits, k, params)

    print(generator)