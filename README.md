# 👨‍💼 README for **Staff Management System (Django)**  

```markdown
# 👨‍💼 Staff Management System (Django)

A web-based staff management system built using **Django**. It allows administrators to manage staff records with full CRUD operations and filtering options.

---

## 🚀 Technology Stack
- **Backend**: Python, Django  
- **Frontend**: HTML, CSS, Bootstrap  
- **Database**: SQLite (default Django DB)  

---

## ✨ Features
- Add new employee records  
- Edit and update employee details  
- Delete employee records  
- List all employees  
- Filter employees by **Name** and **Department**  
- Django Admin Panel integration  

---

## 📸 Screenshots

![WhatsApp Image 2025-08-30 at 20 23 23_a6736fdf](https://github.com/user-attachments/assets/b6b47719-fb6b-4899-99d6-6183c8d8ed55)

![WhatsApp Image 2025-08-30 at 20 23 14_ceb04f78](https://github.com/user-attachments/assets/eda2f453-5316-4579-941e-c3b9b86da110)

![WhatsApp Image 2025-08-30 at 20 23 14_25de74e5](https://github.com/user-attachments/assets/1bc10851-9a98-4862-b969-30b67f6bf69b)

![WhatsApp Image 2025-08-30 at 20 23 15_f40f8d44](https://github.com/user-attachments/assets/2f4ea815-d8ad-4c2b-8071-1fdeb228d646)

![WhatsApp Image 2025-08-30 at 20 23 14_f42131e7](https://github.com/user-attachments/assets/cd2e1cb3-2fff-4586-9a64-99723b1e1374)

---

## ⚙️ Installation & Setup
1. Clone the repository  
   ```bash
   git clone <your-repo-link>
   cd staff-management
Create and activate virtual environment

bash
Copy code
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies

bash
Copy code
pip install -r requirements.txt
Run migrations

bash
Copy code
python manage.py migrate
Start the Django development server

bash
Copy code
python manage.py runserver
Open your browser and go to http://127.0.0.1:8000/

🛠 Challenges Faced
Debugging URL and view mapping errors.

Implementing delete functionality correctly.

Adding filters for employee search.

Solution: Carefully matched URL parameters with view functions and used Django QuerySets for filtering.

✅ Conclusion
This project gave practical experience with Django’s MVC (MVT) pattern, CRUD operations, and admin panel. It is a useful system for managing staff in small organizations.
