def schoolbook_mul(a: int, b: int, n: int) -> int:
    """Schoolbook multiplication used as the base case"""
    product=0
#When the numbers are small enough, we stop the recursion and use the schoolbook method
    for j in range(n):
        if (b >> j) & 1: #move onto next bit of b by shifting right by j and ANDing with 1 to check if the bit is set
            product += a << j #add partial product to running multiplication result by shifting a left by j to align with the current bit of b

    return product

def karatsuba_mul(a: int, b: int, n: int, verbose: bool = False) -> int:
    """Karatsuba multiplication of two n-bit integers a and b"""

    assert 0 <= a < (1 << n) and 0 <= b < (1 << n), \
        "Operands must fit within the specified bit width."

    # Base case: use schoolbook multiplication
    if n <= 2:
        return schoolbook_mul(a, b, n)

    # Split operands into high and low halves
    m = n // 2 #integer division to split each operand into two halves, the result is m
    mask = (1 << m) - 1 #bit mask to select particular bits from a binary number

#split our two operands into their upper and lower halves
    a1 = a >> m #upper bits of a by shifting right by m
    a0 = a & mask #lower bits of a by ANDing with the mask to keep only the lower m bits

    b1 = b >> m
    b0 = b & mask

    # Three recursive multiplications
    z2 = karatsuba_mul(a1, b1, n - m) #z2 = a1 * b1, the product of the upper halves
    z0 = karatsuba_mul(a0, b0, m) #z0 = a0 * b0, the product of the lower halves
    zm = karatsuba_mul(a1 + a0, b1 + b0, m + 1) #zm = (a1 + a0) * (b1 + b0), the product of the sums of the halves

    # Calculate the middle term
    z1 = zm - z2 - z0 #remove the upper and lower products, leaving the two cross products (a1*b0 + a0*b1) which is the middle term of the final product

    # Reconstruct the final product
    result = (z2 << (2 * m)) + (z1 << m) + z0
#z1 is the cross product, so we shift it left by m bits
#z2 is the product of the upper halves, so we shift it left by 2*m bits

    # Display intermediate calculations
    if verbose:
        print(f"\nKaratsuba ({n}-bit): {a} * {b}")
        print(f"  Split: a1={a1}, a0={a0}, b1={b1}, b0={b0}")
        print(f"  z2 = a1*b1 = {z2}")
        print(f"  z0 = a0*b0 = {z0}")
        print(f"  zm = (a1+a0)*(b1+b0) = {zm}")
        print(f"  z1 = zm-z2-z0 = {z1}")
        print(f"  Result = {result}")

    return result


def get_input(name: str, n: int) -> int:
    """Keep asking until the user enters a valid n-bit unsigned integer."""
    while True:
        try:
            value = int(input(f"Enter {name} (0-{(1 << n) - 1}): "))

            if 0 <= value < (1 << n):
                return value

            print(f"  Out of range: must be between 0 and {(1 << n) - 1}.")

        except ValueError:
            print("  Not a valid integer, try again.")


if __name__ == "__main__":

    # Specify operand width
    N = 4

    # Self-test all possible input combinations
    for x in range(1 << N):
        for y in range(1 << N):
            assert karatsuba_mul(x, y, N) == x * y

    print(f"Self-test: all {(1 << N)**2} input combinations pass.\n")

    # Get user inputs
    A = get_input("A", N)
    B = get_input("B", N)

    print(f"\nA = {A:0{N}b} ({A}), B = {B:0{N}b} ({B})")

    # Perform Karatsuba multiplication
    result = karatsuba_mul(A, B, N, verbose=True)

    # Display final result
    print(f"\n{A} * {B} = {result} ({result:0{2*N}b})")
