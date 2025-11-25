
# Long Integer Multiplication

def multiply(num1, num2):
    # Handle zero case
    if num1 == "0" or num2 == "0":
        return "0"

    # Convert strings to lists of integers (reverse for easier multiplication)
    num1 = [int(d) for d in num1[::-1]]
    num2 = [int(d) for d in num2[::-1]]

    # Result can be at most len(num1) + len(num2) digits
    result = [0] * (len(num1) + len(num2))

    # Multiply each digit
    for i in range(len(num1)):
        for j in range(len(num2)):
            result[i + j] += num1[i] * num2[j]
            # Handle carry
            result[i + j + 1] += result[i + j] // 10
            result[i + j] %= 10

    # Remove leading zeros
    while len(result) > 1 and result[-1] == 0:
        result.pop()

    # Reverse back and join as string
    return ''.join(map(str, result[::-1]))


# Example usage
num1 = "987654321987654321"
num2 = "123456789123456789"
product = multiply(num1, num2)
print(product)
