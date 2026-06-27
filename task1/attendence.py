total_classes=50
total_attended_class=42
attendence_percentage=(total_attended_class/total_classes)*100
eligibility_needed=75
student_eligiblity =  attendence_percentage> eligibility_needed 
print("attendence percentage:",attendence_percentage)
print("student eligibility:",student_eligiblity)