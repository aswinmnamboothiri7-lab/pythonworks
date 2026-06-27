def display_student(**kwargs):
    print(kwargs)
    print(kwargs["roll_no"])
    print(kwargs["name"])
    print(kwargs["course"])
display_student(roll_no=12,name="aswin",course="django")
