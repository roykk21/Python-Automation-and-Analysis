# System Health Check Script

**Author:** Koustav Roy

---

## **Description**
This Python script monitors your system's CPU, memory, and disk usage. It generates a health report and sends email alerts if any metric exceeds the set thresholds. This project is designed for educational purposes and can be used to showcase Python skills for internships or personal projects.

---

## **Features**
- Monitors CPU, memory, and disk usage.
- Generates health reports in `.txt` and `.csv` formats.
- Sends email alerts for high resource usage.
- Customizable thresholds for alerts.

---

## **How to Use**

### **1. Prerequisites**
- Python 3.x installed on your system.
- `psutil` library installed (run `pip install psutil` if not already installed).

---

### **2. Setup**
1. **Download the Project:**
   - Clone or download this repository to your local machine.
   - Navigate to the project folder:
     ```bash
     cd C:\Python\Project 2 - System Health Check
     ```

2. **Install Dependencies:**
   - Open Command Prompt and run:
     ```bash
     pip install psutil
     ```

---

### **3. Configure Email Alerts (Optional)**
To enable email alerts, follow these steps:

1. **Open the Script:**
   - Open `System_Health.py` in a text editor (e.g., VS Code, Notepad++).

2. **Update Email Details:**
   - Locate the following lines in the script:
     ```python
     sender_email = "your_email@gmail.com"
     receiver_email = "receiver_email@gmail.com"
     password = "your_email_password"
     ```
   - Replace `your_email@gmail.com` with your Gmail address.
   - Replace `receiver_email@gmail.com` with the email address where you want to receive alerts.
   - Replace `your_email_password` with your Gmail password or an **App Password** (if 2FA is enabled).

3. **Enable Less Secure Apps (Gmail Only):**
   - If you are using Gmail, enable "Less Secure Apps" in your Google Account settings [here](https://myaccount.google.com/lesssecureapps).
   - If 2FA is enabled, generate an **App Password** [here](https://myaccount.google.com/apppasswords) and use it in the script.

---

### **4. Run the Script**
1. Open Command Prompt and navigate to the project folder:
   ```bash
   cd C:\Python\Project 2 - System Health Check