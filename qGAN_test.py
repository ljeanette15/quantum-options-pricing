import numpy as np
from qiskit import QuantumCircuit
import matplotlib.pyplot as plt

# create a function that implements a parameterized circuit using CZ and Ry gates

def get_generator_circuit(nqubits, k, params):
    """
    Constructs a parameterized generator circuit using CZ and Ry gates

    Input: 
        nqubits: number of qubits in the generator

    Output:
        generator_circuit: a parameterized qiskit circuit representing the generator

    """

    generator_circuit = QuantumCircuit(nqubits)

    for i in range(k):

        for q in range(nqubits):
            generator_circuit.ry(params[i][q], q)

        for q in range(nqubits):
            generator_circuit.cz(q, (q+1) % nqubits)

    return generator_circuit



if __name__ == '__main__':

    nqubits = 4  # Number of qubits in the circuit
    k = 10        # Number of layers (each layer is nqubit CZ gates and nqubit Ry gates)
    params = np.zeros((k, nqubits)) # k lists of 0, each with length nqubits

    generator = get_generator_circuit(nqubits, k, params)

    print(generator)