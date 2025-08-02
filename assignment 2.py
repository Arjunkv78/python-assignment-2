print("\n=== LIST OPERATIONS ===")
age_list = [24, 25, 26, 27, 28]
name_list = ["Anu", "Bala", "Chitra", "David", "Esha"]

name_list.append("Yazhini")
age_list.insert(2, 30)
name_list.remove("Yazhini")
age_list.pop()
age_list.extend([29, 30, 26])
age_list.sort(reverse=True)

print("Max age:", max(age_list))
print("Min age:", min(age_list))
print("Sum of ages:", sum(age_list))

print("First name:", name_list[0])
print("Last name:", name_list[-1])
print("Names from index 2 to 4:", name_list[2:5])
print("Names in reverse:", name_list[::-1])


print("\n=== DICTIONARY OPERATIONS ===")
student_marks = {
    "Anu": 75,
    "Bala": 60,
    "Chitra": 90,
    "David": 50,
    "Esha": 85
}

print("Chitra's mark:", student_marks["Chitra"])
student_marks["Janani"] = 80
student_marks["Bala"] = 82

print("Keys:", student_marks.keys())
print("Values:", student_marks.values())
print("Items:", student_marks.items())


print("\n=== SET OPERATIONS ===")
my_set = {'a', 'e', 'i', 'o', 'u', 'a', 'a', 'i'}
print("my_set:", my_set)

try:
    my_set[4] = 's'
except Exception as e:
    print("Error:", e)

set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))


print("\n=== PERFORMANCE CATEGORY ===")
score = int(input("Enter your score (0 to 10): "))

if score > 7:
    print("Above Average: Great job! Keep up the good work.")
elif 4 <= score <= 7:
    print("Average: Good effort! Keep practicing, there's room for improvement.")
else:
    print("Below Average: Need to improve your performance, consistent practice will lead to better results.")