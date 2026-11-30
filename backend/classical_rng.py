import random

def generate_demo_prng_bits(length=256, seed=41):
    generator = random.Random(seed)

    bits = []

    for _ in range(length):
        bits.append(str(generator.randint(0, 1)))

    return "".join(bits)
print(generate_demo_prng_bits())
import secrets


def generate_secure_random_bits(length=256):
    random_number = secrets.randbits(length)

    bits = format(random_number, f"0{length}b")

    return bits
bits = generate_secure_random_bits(256)

print(bits)
print("Length:", len(bits))
