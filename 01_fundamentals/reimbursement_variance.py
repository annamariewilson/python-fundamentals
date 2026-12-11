claim_id = "000123"
expected = 800
actual = 650

# Calculate the variance
variance = actual - expected
print(variance)

# Classify the claim
if actual < expected:
    print("Underpaid")

elif actual > expected:
    print("Overpaid")

elif actual == expected:
    print("Paid Correctly")
