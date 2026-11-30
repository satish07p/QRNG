def bit_frequency(bits):
    zeros = bits.count("0")
    ones = bits.count("1")
    total = len(bits)

    return {
        "zeros": zeros,
        "ones": ones,
        "zero_percentage": (zeros / total) * 100,
        "one_percentage": (ones / total) * 100
    }
if __name__ == "__main__":
    bits = "1010101011001100"

    print(bit_frequency(bits))
import math


def shannon_entropy(bits):
    if not bits:
        return 0.0

    zeros = bits.count("0")
    ones = bits.count("1")
    total = len(bits)

    entropy = 0.0

    for count in (zeros, ones):
        if count == 0:
            continue

        probability = count / total

        entropy -= probability * math.log2(probability)

    return entropy
print(shannon_entropy("000000000000"))
print(shannon_entropy("010101010101"))
print(shannon_entropy("001010011001"))
def count_runs(bits):
    if not bits:
        return 0

    runs = 1

    for i in range(1, len(bits)):
        if bits[i] != bits[i - 1]:
            runs += 1

    return runs
import math


def bit_frequency(bits):
    zeros = bits.count("0")
    ones = bits.count("1")
    total = len(bits)

    return {
        "zeros": zeros,
        "ones": ones,
        "zero_percentage": round((zeros / total) * 100, 2),
        "one_percentage": round((ones / total) * 100, 2)
    }


def shannon_entropy(bits):
    if not bits:
        return 0.0

    zeros = bits.count("0")
    ones = bits.count("1")
    total = len(bits)

    entropy = 0.0

    for count in (zeros, ones):
        if count == 0:
            continue

        probability = count / total
        entropy -= probability * math.log2(probability)

    return round(entropy, 6)


def count_runs(bits):
    if not bits:
        return 0

    runs = 1

    for i in range(1, len(bits)):
        if bits[i] != bits[i - 1]:
            runs += 1

    return runs


def analyze_bits(bits):
    if not bits:
        raise ValueError("Bit sequence cannot be empty")

    if any(bit not in "01" for bit in bits):
        raise ValueError("Input must contain only 0 and 1")

    return {
        "length": len(bits),
        "frequency": bit_frequency(bits),
        "shannon_entropy": shannon_entropy(bits),
        "runs": count_runs(bits)
    }