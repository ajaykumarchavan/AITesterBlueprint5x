#Calculate the letter grade based on a numeric score. 
# A: 90-100, 
# B: 80-89, 
# C: 70-79, 
# D: 60-69, 
# F: below 60.

# user_input = 89
# o/p = B

user_input_score= int(input("Enter your score"))

if user_input_score >=90 and user_input_score<=100:
    print("Grade: A")
elif user_input_score >=80 and user_input_score<=89:
    print("Grade: B")
elif user_input_score>=70 and user_input_score<=79:
    print("Grade: C")
elif user_input_score>=60 and user_input_score<=69:
    print("Grade: D")
else:
    print("Grade: F")