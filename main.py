name = (input("Enter the name of student : "))
marks_maths = int(input("Enter the maths score : "))
marks_science = int(input("Enter the science score : "))
marks_social = int(input("Enter the social score : "))
marks_english = int(input("Enter the english score : "))
marks_second_language = int(input("Enter the second language score : "))

total_marks = f"{marks_maths + marks_science + marks_social + marks_english + marks_second_language}/500"
list_marks = []
list_marks.append(marks_maths)
list_marks.append(marks_science)
list_marks.append(marks_social)
list_marks.append(marks_english)
list_marks.append(marks_second_language)

persentage_marks = f"{sum(list_marks)/500 * 100}"

def Grade():
    if 90 <= (sum(list_marks)/500 * 100) <= 100:
        return "The sudent secured Grade A"
    elif 80 <= (sum(list_marks)/500 * 100) < 90:
        return "The sudent secured Grade B"
    elif 70 <= (sum(list_marks)/500 * 100) < 80:
        return "The sudent secured Grade C"
    elif 60 < (sum(list_marks)/500 * 100) < 70:
        return "The sudent secured Grade D"
    elif 50 <= (sum(list_marks)/500 * 100) < 60:
        return "The sudent secured Grade E"
    elif (sum(list_marks)/500 * 100) < 50:
        return "The sudent secured Grade F"

print(f"THE REPORT CARD OF STUDENT {name}")
print(f"Name of the student is : {name}")
print(f"Total marks secured is : {total_marks}")
print(f"The persentage of the student secured is : {persentage_marks}")
print(Grade())


with open("reportcard.txt" , "w") as f :
    f.write(f"THE REPORT CARD OF STUDENT {name} \n" )
    f.write(f"Name of the student is : {name} \n")
    f.write(f"Total marks secured is : {total_marks} \n ")
    f.write(f"The persentage of the student secured is : {persentage_marks} \n ")
    f.write(f"{Grade()} \n")