from abc import ABC, abstractmethod   # For Abstraction

# ======= ABSTRACT BASE CLASS =======
class Person(ABC):
    def __init__(self, name, age):
        self.__name = name   # encapsulated attributes
        self.__age = age

    # getter and setter (Encapsulation)
    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        self.__age = age

    @abstractmethod
    def display_details(self):   # Abstraction
        pass


# ======= INHERITANCE & POLYMORPHISM =======
class Doctor(Person):
    def __init__(self, name, age, specialization, available_time):
        super().__init__(name, age)
        self.specialization = specialization
        self.available_time = available_time

    # Polymorphism — same method name, different behavior
    def display_details(self):
        print(f"Dr. {self.get_name()} ({self.specialization}) - Available: {self.available_time}")


class Patient(Person):
    def __init__(self, name, age, disease):
        super().__init__(name, age)
        self.disease = disease

    def display_details(self):
        print(f"Patient: {self.get_name()}, Age: {self.get_age()}, Disease: {self.disease}")


# ======= MAIN SYSTEM CLASS =======
class HospitalSystem:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, name, age, specialization, available_time):
        doctor = Doctor(name, age, specialization, available_time)
        self.doctors.append(doctor)
        print(f"\n✅ Doctor {name} added successfully!")

    def register_patient(self, name, age, disease):
        patient = Patient(name, age, disease)
        self.patients.append(patient)
        print(f"\n✅ Patient {name} registered successfully!")

    def show_doctors(self):
        print("\n🩺 List of Doctors:")
        if not self.doctors:
            print("No doctors available.")
        else:
            for doctor in self.doctors:
                doctor.display_details()   # polymorphism in action

    def show_appointments(self):
        print("\n📅 Appointments:")
        if not self.appointments:
            print("No appointments booked yet.")
        else:
            for appt in self.appointments:
                print(f"Patient: {appt['patient'].get_name()} → Doctor: {appt['doctor'].get_name()} ({appt['doctor'].specialization})")

    def book_appointment(self, patient_name, doctor_name):
        patient = next((p for p in self.patients if p.get_name() == patient_name), None)
        doctor = next((d for d in self.doctors if d.get_name() == doctor_name), None)

        if not patient:
            print(f"❌ Patient '{patient_name}' not found.")
            return
        if not doctor:
            print(f"❌ Doctor '{doctor_name}' not found.")
            return

        self.appointments.append({"patient": patient, "doctor": doctor})
        print(f"\n✅ Appointment booked for {patient.get_name()} with Dr. {doctor.get_name()}.")


# ======= MAIN MENU =======
def main():
    hospital = HospitalSystem()

    while True:
        print("\n=== 🏥 Hospital Management System ===")
        print("1. Add Doctor")
        print("2. Register Patient")
        print("3. Book Appointment")
        print("4. Show All Doctors")
        print("5. Show All Appointments")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter Doctor Name: ")
            age = input("Enter Doctor Age: ")
            specialization = input("Enter Specialization: ")
            time = input("Enter Available Time (e.g. 10AM - 4PM): ")
            hospital.add_doctor(name, age, specialization, time)

        elif choice == '2':
            name = input("Enter Patient Name: ")
            age = input("Enter Age: ")
            disease = input("Enter Disease Description: ")
            hospital.register_patient(name, age, disease)

        elif choice == '3':
            patient_name = input("Enter Patient Name: ")
            doctor_name = input("Enter Doctor Name: ")
            hospital.book_appointment(patient_name, doctor_name)

        elif choice == '4':
            hospital.show_doctors()

        elif choice == '5':
            hospital.show_appointments()

        elif choice == '6':
            print("👋 Exiting... Thank you!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
