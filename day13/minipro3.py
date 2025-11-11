class Doctor:
    """Represents a doctor with a name, specialization, and availability."""
    def __init__(self, name, specialization, timings):
        self.name = name
        self.specialization = specialization
        # Timings should be a string or structured data, e.g., "Mon-Fri 9am-5pm"
        self.timings = timings
        self.appointments = []

    def __str__(self):
        return f"Dr. {self.name} | Specialization: {self.specialization} | Available: {self.timings}"

class Patient:
    """Represents a patient with a name, age, and disease description."""
    def __init__(self, name, age, disease_description):
        self.name = name
        self.age = age
        self.disease_description = disease_description
        self.appointments = []

    def __str__(self):
        return f"Patient: {self.name} | Age: {self.age} | Disease: {self.disease_description}"

class Appointment:
    """Represents a booked appointment linking a patient and a doctor."""
    def __init__(self, doctor, patient, time_slot):
        self.doctor = doctor
        self.patient = patient
        self.time_slot = time_slot

    def __str__(self):
        return (f"APPOINTMENT: Dr. {self.doctor.name} with Patient {self.patient.name} "
                f"at {self.time_slot}")

class ClinicSystem:
    """Manages doctors, patients, and the booking process."""
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    # --- Doctor Management ---
    def add_doctor(self, name, specialization, timings):
        doctor = Doctor(name, specialization, timings)
        self.doctors.append(doctor)
        print(f"[SYSTEM] Added new doctor: Dr. {name}")
        return doctor

    def show_doctors(self):
        print("\n--- Available Doctors ---")
        if not self.doctors:
            print("No doctors registered yet.")
        for doc in self.doctors:
            print(doc)
        print("-------------------------")

    # --- Patient Management ---
    def register_patient(self, name, age, disease_description):
        patient = Patient(name, age, disease_description)
        self.patients.append(patient)
        print(f"[SYSTEM] Registered new patient: {name}")
        return patient

    def show_patients(self):
        print("\n--- Registered Patients ---")
        if not self.patients:
            print("No patients registered yet.")
        for p in self.patients:
            print(p)
        print("-------------------------")

    # --- Appointment Management ---
    def book_appointment(self, doctor, patient, time_slot):
        # In a real system, you'd check if the slot is already taken.
        appointment = Appointment(doctor, patient, time_slot)
        self.appointments.append(appointment)
        doctor.appointments.append(appointment)
        patient.appointments.append(appointment)
        print(f"[SYSTEM] Booked appointment for {patient.name} with Dr. {doctor.name} at {time_slot}")
        return appointment

    def show_all_appointments(self):
        print("\n--- All Booked Appointments ---")
        if not self.appointments:
            print("No appointments booked yet.")
        for app in self.appointments:
            print(app)
        print("-------------------------------")

# =============================================
# DEMONSTRATION OF USAGE
# =============================================

# 1. Initialize the system
clinic = ClinicSystem()

# 2. Add doctors
print("--- Setup Doctors ---")
doc1 = clinic.add_doctor("Sam", "Cardiology", "Mon, Wed, Fri 9am-1pm")
doc2 = clinic.add_doctor("Rohan", "Pediatrics", "Tue, Thu 10am-4pm")

# 3. Register patients
print("\n--- Register Patients ---")
pat1 = clinic.register_patient("Arun", 30, "Chest pain")
pat2 = clinic.register_patient("Brik", 5, "Fever and cough")
pat3 = clinic.register_patient("kate", 45, "Routine checkup")

# 4. View all doctors
clinic.show_doctors()

# 5. A patient books an appointment with a doctor
print("\n--- Booking Appointments ---")
clinic.book_appointment(doc1, pat1, "Wednesday 10:00 AM")
clinic.book_appointment(doc2, pat2, "Tuesday 11:00 AM")

# 6. Show all appointments in the system
clinic.show_all_appointments()
