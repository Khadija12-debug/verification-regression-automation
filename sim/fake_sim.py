import sys
import random

# Read the test name and seed from the command line
test_name = sys.argv[1]
seed = sys.argv[2]

# Set the random seed so the result is repeatable
random.seed(int(seed))

print(f"Starting simulation for {test_name} with seed {seed}...")
print("Running testbench...")

# Simulate a random pass or fail (1 in 10 chance of failing)
if random.randint(1, 10) == 1:
    print("UVM_ERROR: Data mismatch found in scoreboard!")
    print("TEST_FAILED")
else:
    print("Coverage: 95%")
    print("TEST_PASSED")