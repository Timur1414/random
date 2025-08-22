# Hash_DRBG https://ru.wikipedia.org/wiki/NIST_SP_800-90A#Hash_DRBG
import hashlib


def srand(seed: int):
    return str(seed).encode()

reseed_counter = 1
V = srand(1)
C = 1

def hash_df(input_string, num_bytes):
    temp = b''
    counter = 0x01
    while len(temp) < num_bytes:
        counter_byte = bytes([counter])
        input_len = (num_bytes * 8).to_bytes(4, 'big')
        block = counter_byte + input_string + input_len
        temp += hashlib.sha256(block).digest()
        counter += 1
    return temp[:num_bytes]

def update(V):
    input_data = b'\x02' + V
    seed_length = 1
    new_V = hash_df(input_data, seed_length)
    new_C = hash_df(b'\x00' + new_V, seed_length)
    return new_V, new_C

def generate(num_bytes: int):
    global reseed_counter, V, C
    temp = b''
    seed = 1
    while len(temp) < num_bytes:
        V = hashlib.sha256(V).digest()
        temp += V
    result = temp[:num_bytes]
    V, C = update(V)
    reseed_counter += 1
    return result

def rand() -> int:
    generated_value = generate(4)
    bin_str = ''.join(format(byte, '08b') for byte in generated_value)
    value = int(bin_str, 2)
    return value

def rand_between(a: int, b: int) -> int:
    value = rand()
    return (a + value % b) % b

def main():
    print(rand_between(1, 4))
    print(rand_between(1, 4))
    print(rand_between(1, 4))
    print(rand_between(1, 4))
    print(rand_between(1, 4))
    print(rand_between(1, 4))


if __name__ == '__main__':
    main()
