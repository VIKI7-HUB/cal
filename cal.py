import sys
marks = list(map(int, sys.argv[1:]))

avg = sum(marks) / len(marks)
print("Average:", avg)

if avg >= 75:
    print("Grade A")
elif avg >= 60:
    print("Grade B")
elif avg >= 50:
    print("Grade C")
else:
    print("Fail")
