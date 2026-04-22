if marks>=40 and attendance>=75 and has_id=="yes":
    print(f"ALLOW FOR FINAL EXAM") 
else:
    print("NOT ALLOWED FOR FINAL EXAM") 
    #CHINED CPMPARISION
    if 18<=age<=25:
        print("AGE IS VALIDE STUDENT RANGE")
    else:
        print("AGE IS NOT IN VALID RANGE")
    #TERNARY OPERATOR
    result = "PASS" if marks>=40 else "FAIL"
    print(f"your result is {result}")