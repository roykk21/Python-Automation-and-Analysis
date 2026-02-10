import psutil
import datetime
import csv
import smtplib
from email.mime.text import MIMEText

CPU_THRESHOLD = 80  # Alert if CPU usage > 80%
MEMORY_THRESHOLD = 80  # Alert if memory usage > 80%
DISK_THRESHOLD = 90  # Alert if disk usage > 90%

def get_user_thresholds():
    print("Set your thresholds (in %):")
    cpu_threshold = int(input("CPU Threshold (e.g., 80): ") or 80)
    memory_threshold = int(input("Memory Threshold (e.g., 80): ") or 80)
    disk_threshold = int(input("Disk Threshold (e.g., 90): ") or 90)
    return cpu_threshold, memory_threshold, disk_threshold

def get_system_metrics():
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent
    return cpu_usage, memory_usage, disk_usage

def generate_report(cpu, memory, disk):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report = (
        f"System Health Report - {timestamp}\n"
        f"CPU Usage: {cpu}%\n"
        f"Memory Usage: {memory}%\n"
        f"Disk Usage: {disk}%\n"
    )
    return report, timestamp

def check_alerts(cpu, memory, disk, cpu_threshold, memory_threshold, disk_threshold):
    alerts = []
    if cpu > cpu_threshold:
        alerts.append(f"High CPU Usage: {cpu}%")
    if memory > memory_threshold:
        alerts.append(f"High Memory Usage: {memory}%")
    if disk > disk_threshold:
        alerts.append(f"High Disk Usage: {disk}%")
    return alerts

def save_report(report, alerts, timestamp, cpu, memory, disk):
    # Save to TXT
    with open("system_health_report.txt", "a") as txt_file:
        txt_file.write(report)
        if alerts:
            txt_file.write("ALERTS:\n")
            for alert in alerts:
                txt_file.write(f"- {alert}\n")
        txt_file.write("\n")

    # Save to CSV
    with open("system_health_report.csv", "a", newline='') as csv_file:
        writer = csv.writer(csv_file)
        if csv_file.tell() == 0:  # Write header if file is empty
            writer.writerow(["Timestamp", "CPU Usage (%)", "Memory Usage (%)", "Disk Usage (%)", "Alerts"])
        writer.writerow([timestamp, cpu, memory, disk, "; ".join(alerts) if alerts else "None"])

def send_email_alert(alerts):
    if not alerts:
        return

    sender_email = "your_email@gmail.com"  # Replace with your email
    receiver_email = "receiver_email@gmail.com"  # Replace with receiver email
    password = "your_email_password"  # Replace with your email password

    subject = "System Health Alert!"
    body = "The following issues were detected:\n\n" + "\n".join(f"- {alert}" for alert in alerts)

    message = MIMEText(body)
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        print("Email alert sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    cpu_threshold, memory_threshold, disk_threshold = get_user_thresholds()
    cpu, memory, disk = get_system_metrics()
    report, timestamp = generate_report(cpu, memory, disk)
    alerts = check_alerts(cpu, memory, disk, cpu_threshold, memory_threshold, disk_threshold)

    print("\n" + report)
    if alerts:
        print("ALERTS:")
        for alert in alerts:
            print(f"- {alert}")

    save_report(report, alerts, timestamp, cpu, memory, disk)
    send_email_alert(alerts)

if __name__ == "__main__":
    main()