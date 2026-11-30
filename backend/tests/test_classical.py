from classical_rng import generate_secure_random_bits
from randomness_analysis import analyze_bits


bits = generate_secure_random_bits(256)

print("Generated Bits:")
print(bits)

print("\nAnalysis:")

result = analyze_bits(bits)

print(result)