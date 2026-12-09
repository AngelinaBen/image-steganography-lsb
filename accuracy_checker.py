
def check_accuracy(original, extracted):

    original_bits = ''.join(format(b, '08b') for b in original.encode('utf-8'))
    extracted_bits = ''.join(format(b, '08b') for b in extracted.encode('utf-8'))

    total_bits = len(original_bits)
    matching_bits = 0

    for i in range(min(len(original_bits), len(extracted_bits))):
        if original_bits[i] == extracted_bits[i]:
            matching_bits += 1

    accuracy = (matching_bits / total_bits) * 100
    errors = total_bits - matching_bits
    ber = errors / total_bits

    return accuracy, ber


original = input("Enter original message: ")
extracted = input("Enter extracted message: ")

accuracy, ber = check_accuracy(original, extracted)

print(f"Extraction Accuracy: {accuracy:.2f}%")
print(f"Bit Error Rate: {ber:.4f}")

