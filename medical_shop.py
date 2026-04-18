from abc import ABC, abstractmethod

# Payment Interface (Abstraction)
class PaymentMethod(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

# Payment Types
class CashPayment(PaymentMethod):
    def process_payment(self, amount):
        print(f"😊 Paid ₹{amount} via Cash. Thank you!")

class UPIPayment(PaymentMethod):
    def process_payment(self, amount):
        print(f"😊 Paid ₹{amount} via UPI. Transaction Successful!")

class CardPayment(PaymentMethod):
    def process_payment(self, amount):
        print(f"😊 Paid ₹{amount} via Card. Payment Accepted!")

# Patient Details Class
class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Medical Shop Class
class MedicalShop:
    def __init__(self):
        self.shop_name = "Global Pharmacy"
        # Issue: (Tablet Name, Price)
        self.inventory = {
            "Fever": ("Paracetamol", 45),
            "Cold": ("Okacet", 30),
            "Body Pains": ("Dolo 650", 30),
            "Stomach Ache": ("Meftal-Spas", 50),
            "Cough": ("Ascoril Syrup", 110),
            "Headache": ("D’Cold Total", 15),
            "Infection": ("Amoxicillin", 75)
        }

    def show_stock(self):
        print(f"\n--- {self.shop_name} Inventory ---")
        print(f"{'Health Issue':<15} | {'Medicine':<15} | {'Price'}")
        print("-" * 45)
        for issue, (med, price) in self.inventory.items():
            print(f"{issue:<15} | {med:<15} | ₹{price}")

# Order Processing Class
class PharmacyOrder:
    def __init__(self, patient, shop):
        self.patient = patient
        self.shop = shop
        self.cart = []
        self.total = 0

    def add_medicine(self, issue):
        if issue in self.shop.inventory:
            med_name, price = self.shop.inventory[issue]
            self.cart.append(med_name)
            self.total += price
            print(f"✅ Added {med_name} for {issue}")
        else:
            print(f"❌ Sorry, we don't have medicine for '{issue}' right now.")

    def generate_bill(self):
        print("\n" + "="*30)
        print(f"       PATIENT BILL")
        print("="*30)
        print(f"Patient Name : {self.patient.name}")
        print(f"Patient Age  : {self.patient.age}")
        print(f"Medicines    : {', '.join(self.cart)}")
        print(f"Total Amount : ₹{self.total}")
        print("="*30)

def main():
    print("Welcome to Global Pharmacy Management System")
    
    # Patient Information
    p_name = input("Enter Patient Name: ")
    p_age = input("Enter Patient Age: ")
    patient = Patient(p_name, p_age)
    
    shop = MedicalShop()
    order = PharmacyOrder(patient, shop)
    
    shop.show_stock()
    
    # Asking for Health Issues
    while True:
        issue = input("\nWhat is your health issue? (or type 'done' to pay): ").title()
        if issue == "Done":
            break
        order.add_medicine(issue)

    # Payment Section
    if order.total > 0:
        order.generate_bill()
        print("\nChoose Payment Mode:")
        print("1: Cash | 2: UPI | 3: Card")
        choice = input("Select (1/2/3): ")

        payment = None
        if choice == "1": payment = CashPayment()
        elif choice == "2": payment = UPIPayment()
        elif choice == "3": payment = CardPayment()

        if payment:
            payment.process_payment(order.total)
            print("\nVisit again Sir! 😊")
        else:
            print("Invalid Payment Mode selected.")
    else:
        print(f"\nNo medicines selected for {patient.name}. Visit again Sir! 😊")

if __name__ == "__main__":
    main()