# tuple patient record
# add_patient(appointments, patient_tuple)
# show_appointments(appointments)
# cancel_appointments(appointments, name)
# menu

# patient record
patient_tuple = (
    ['Zanele Mokoena', 34, 'Hyertension', 'Dr Naidoo'],
    ['Thabo Sithole', 52, 'Back Pain', 'Dr Adams'],
    ['Maru Mshumpela', 1, 'Vaccine & check-up', 'Dr Khumbula']
)

# add patient function
def add_patient(appointments, patient_tuple):
   appointments.append(patient_tuple)
   return appointments

# show appointments function
def show_appointments(appointments):
   if not appointments:
      print("No appointments scheduled.")
      return
   for i in range(len(appointments)):
      #tuple indexing: [0]=name, [1]=age, [2]=condition, [3]=doctor
      print(f"{i + 1}. {appointments[i][0]} | Age: {appointments[i][1]} | Condition: {appointments[i][2]} | {appointments[i][3]}")
      
    
