import os
import subprocess

# 1. Define our tests and the number of runs
tests_to_run = ["apb_smoke_test", "apb_random_test", "uart_test"]
seeds_to_run = [1, 2, 3, 4, 5] # We will run each test 5 times

passed = 0
failed = 0
failed_runs = []

# 2. Loop through each test and each seed
for test in tests_to_run:
    for seed in seeds_to_run:
        log_filename = f"logs/{test}_seed_{seed}.log"
        
        # 3. Run the simulator and save output to a log file
        with open(log_filename, "w") as log_file:
            # This calls our fake_sim.py script!
            subprocess.run(["python", "sim/fake_sim.py", test, str(seed)], stdout=log_file)
            
        # 4. Read the log file to see if it passed or failed
        with open(log_filename, "r") as log_file:
            log_content = log_file.read()
            
            if "TEST_PASSED" in log_content:
                passed += 1
            else:
                failed += 1
                failed_runs.append(f"{test} with seed {seed}")
""" 5. Print the Final Report
print("=========================================")
print("REGRESSION SUMMARY")
print("=========================================")
print(f"Total Simulations Run: {passed + failed}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed > 0:
    print("\nFailed Scenarios (Needs Debugging):")
    for fail in failed_runs:
        print(f"- {fail}")
print("=========================================")"""

# 5. Generate an HTML Report
html_content = f"""
<html>
<head><title>Verification Regression Report</title></head>
<body style="font-family: Arial;">
    <h2>Regression Results</h2>
    <p><b>Total Tests:</b> {passed + failed}</p>
    <p style="color: green;"><b>Passed:</b> {passed}</p>
    <p style="color: red;"><b>Failed:</b> {failed}</p>
"""
if failed > 0:
    html_content += "<h3>Failed Scenarios:</h3><ul>"
    for fail in failed_runs:
        html_content += f"<li>{fail}</li>"
    html_content += "</ul>"

html_content += "</body></html>"

# Save the HTML to the reports folder
with open("reports/regression_report.html", "w") as report_file:
    report_file.write(html_content)

print("Regression complete! Open 'reports/regression_report.html' in your browser to view the results.")