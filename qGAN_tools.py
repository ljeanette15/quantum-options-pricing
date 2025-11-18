import numpy as np
from qiskit import QuantumCircuit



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
