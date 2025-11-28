import sys

# Expecting scores as command-line arguments
# Example: python scores.py 10 20 30 40

if len(sys.argv) < 2:
    print("Usage: python scores.py <score1> <score2> <score3> ...")
    sys.exit(1)

# Convert all arguments (except script name) into float values
scores = [float(value) for value in sys.argv[1:]]

# Calculations
total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

# Output
print(f"Scores entered: {scores}")
print(f"Sum of scores: {total}")
print(f"Average of scores: {average:.2f}")
print(f"Maximum score: {maximum}")
print(f"Minimum score: {minimum}")
