student_scores = {"Alisha": 96, "Avik": 98,
                  "Arjun": 94, "Asha": 99, "Hrihan The Great": 100}
print(f"The scores of all the students this year is {student_scores}")
print(f"\n{max(student_scores)} is the maximum marks scored and {min(student_scores)} is the minimum marks scored")
print(f"\nMarks scored by Avik are {student_scores.get("Avik")}")
get_marks = input("\nPlease enter the name of whose marks you want to see: ")
print(student_scores.get(get_marks, "Sorry this students marks arent out yet"))
class_avg = 0
for name, marks in student_scores.items():
    class_avg = class_avg + marks
class_avg = class_avg / 5
print(f"The class avereage is {class_avg}")
