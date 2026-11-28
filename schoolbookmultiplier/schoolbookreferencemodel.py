def schoolbookmultiplier4bit(a: int, b: int, verbose: bool = False) -> int:
    """Schoolbook multiplication of two 4-bit unsigned integers a and b"""
    assert 0 <= a < 16 and 0 <= b < 16, "Operands must be 4-bit unsigned integers (0-15)"

    a_bits = [(a >> i) & 1 for i in range(4)] #Rewrite LSB to MSB for a (e.g. 1010 -> [0,1,0,1])
    b_bits = [(b >> i) & 1 for i in range(4)] #Rewrite LSB to MSB for b

    product = 0 #where the final product will be stored
    for j in range(4):                      #loop goes through each of the four bits of b
        pp = 0                              #partial product: a AND b[j], built bit by bit
        for i in range(4):
            pp |= (a_bits[i] & b_bits[j]) << i  #generating partial products by ANDing each bit of B with all four bits of A

        shifted = pp << j                   #align to bit position j, shifting the partial product to the right position
        product += shifted                  #the shifted partial product is then added to the result

        if verbose:
            print(f"b[{j}]={b_bits[j]}  pp={pp:04b}  shifted={shifted:08b}")

    return product & 0xFF                   # 8-bit result (max 15*15 = 225, as two 4-bit unsigned numbers produce a max result of 225)


def get_4bit_input(name: str) -> int:
    """Keep asking until the user enters a valid 4-bit unsigned integer (0-15)."""
    while True:
        try:
            value = int(input(f"Enter {name} (0-15): "))
            if 0 <= value <= 15:
                return value
            print("Out of range: must be between 0 and 15.")
        except ValueError:
            print("Not a valid integer. Please try again.")


if __name__ == "__main__":
    A = get_4bit_input("A")
    B = get_4bit_input("B")

    print(f"\nA = {A:04b} ({A}),  B = {B:04b} ({B})\n")
    result = schoolbookmultiplier4bit(A, B, verbose=True)
    print(f"\n{A} * {B} = {result}  ({result:08b})")
