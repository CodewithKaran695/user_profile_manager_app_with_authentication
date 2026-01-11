# Profile Manager Website (Django)

A simple Django-based web application that allows users to securely sign up, log in, and manage their personal profiles. The project focuses on implementing authentication, profile management, and proper access control using Django best practices.

---

## 🚀 Features

- User Signup, Login, and Logout
- Home page with authentication entry points (Signup / Login)
- Dashboard accessible only to authenticated users
- View Profile functionality
- Edit Profile functionality
- One-to-One relationship between User and Profile
- Automatic profile creation using Django signals
- Authentication restrictions to ensure:
  - Only logged-in users can access the dashboard
  - Users can only view or edit their own profiles
- Media handling for profile-related data

---

## 🧭 User Flow

1. User lands on the **Home Page**
2. User chooses to **Sign Up** or **Log In**
3. On successful authentication:
   - User is redirected to the **Dashboard**
4. From the dashboard, the user can:
   - View Profile
   - Edit Profile
5. Profile data is securely stored and managed per user

---

## 🧱 Tech Stack

- **Backend:** Django
- **Authentication:** Django built-in auth system
- **Database:** SQLite (default, can be replaced)
- **Frontend:** Django Templates (HTML/CSS)
- **Media Handling:** Django media configuration
- **Signals:** Django signals for automatic profile creation

---

## 🔐 Security & Access Control

- Used `login_required` decorators to protect sensitive views
- Implemented authorization checks to prevent unauthorized profile access
- Each user is linked to exactly one profile using a OneToOne relationship

---

## 🧩 Key Concepts Implemented

- Django Authentication System
- OneToOneField relationships
- Django Signals (`post_save`)
- Django Forms & ModelForms
- Media file handling
- View-level access control
- Clean app separation and project structure

---

## 📂 Project Structure (Simplified)

