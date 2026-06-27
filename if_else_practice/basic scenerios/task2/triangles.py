angle1=(int(input("enter angle 1")))
angle2=(int(input("enter angle 2")))
angle3=(int(input("enter angle 3")))
if angle1+angle2>angle3 and angle1+angle3>angle2 and angle2+angle3>angle1:
    if angle1==angle2==angle3:
        print("equilateral triangle")

    elif angle1==angle2 or angle2==angle3 or angle1==angle3:
        print("isoceles triangle")
    else:
        print("scalene")

else:
    print("not a valid triangle")
     