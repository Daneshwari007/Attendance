name = input("Enter employee name:")
emp_id = int(input("Enter employee id:"))
total_days float(input("Enter total working days:"))
attended_days float(input("Enter attended days:"))

if total_days <=0 or attended_days < 0 or attended_days > total_days:
  print("Invalied attended days")

percentage = (total_days*attended_days)/100

print("/n=== EMPLOYEES ATTENDED DETAILS===")
print("Employee Name:",name)
print("Employee ID:",emp_id)
print("Total Working Days:",total_days)
print("Attended Days:",attended_days)
print("Percentage:",percentage,"%")

if attendance>=75:
  prin("Eligibility Status:",Eligibale)
else:
  print("Eligibility Status:", Not Eligibale)

  
                 
