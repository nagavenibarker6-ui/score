import sys
if len(sys.argv) > 1:
    script_name = sys.argv[0]
    scores = list(map(int, sys.argv[1:]))
    print("User provided input values:")
else:
    script_name = sys.argv[0]
    scores = [50, 60, 70, 80]    
    print("No input given -- using default values:")
total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)
print("Script Name:", script_name)
print("Scores:", scores)
print("Sum of scores:", total)
print("Average of scores:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)