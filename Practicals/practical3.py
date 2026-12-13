#Q. Hospital Patient Management System

"""Create a Python program to manage patient registration and consultation using multithreading. 
1. Create a class named Patient with: 
2. Create two threads: 
3. The Registration Thread should display patient details. 
4. The Consultation Thread should display consultation status. 
5. Handle the following exceptions: 
"""


import threading

class Patient:
    def __init__(self, pid, name, disease):
        if not pid.isdigit():
            raise ValueError("Patient ID must be numeric")
        if name.strip() == "":
            raise ValueError("Patient Name cannot be empty")
        if disease.strip() == "":
            raise ValueError("Disease Name cannot be empty")

        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("\nPatient Registration Details")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    def consultation(self):
        print("\nConsultation Status: Patient is under consultation.")


try:
    pid = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease Name: ")

    p = Patient(pid, name, disease)

    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)
