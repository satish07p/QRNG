
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler


def generate_quantum_bits(length=256):

    bits = []

    sampler = StatevectorSampler()

    while len(bits) < length:

        circuit = QuantumCircuit(1)

        circuit.h(0)

        circuit.measure_all()

        shots = min(256, length - len(bits))

        result = sampler.run(
            [circuit],
            shots=shots
        ).result()

        counts = result[0].data.meas.get_counts()

        for bitstring, count in counts.items():
            bits.extend(bitstring * count)

    return "".join(bits[:length])


if __name__ == "__main__":

    bits = generate_quantum_bits(256)

    print("Quantum bits:", bits)

    print("Total bits:", len(bits))
