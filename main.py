import os

print("1. Create DB")
print("2. Train Model")
print("3. Run Dashboard")

choice = input("Enter choice: ")

if choice == "1":
    os.system("python src/create_db.py")
elif choice == "2":
    os.system("python src/train_model.py")
elif choice == "3":
    os.system("python -m streamlit run app/dashboard.py")