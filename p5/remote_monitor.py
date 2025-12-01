import paramiko
import time
import re

REMOTE_HOST = "10.81.1.116"
USERNAME = "interns"
PASSWORD = "123123"

ALERT_LOG = "alerts.log"


def send_cmd(channel, cmd):
    """Send command and return output."""
    channel.send(cmd + "\n")
    time.sleep(1)
    output = channel.recv(99999).decode()
    return output


def extract_cpu(cpu_output):
    match = re.search(r"(\d+\.\d+)\s*us,", cpu_output)
    return float(match.group(1)) if match else None


def extract_disk(disk_output):
    match = re.search(r"(\d+)%", disk_output)
    return int(match.group(1)) if match else None


def monitor():
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    print("Connecting to remote VM...")
    ssh.connect(REMOTE_HOST, username=USERNAME, password=PASSWORD)

    channel = ssh.invoke_shell()
    print("Persistent SSH shell established.\n")

    while True:
        print("Collecting system stats...")

        cpu_raw = send_cmd(channel, "top -bn1 | head -5")
        mem_raw = send_cmd(channel, "free -m")
        disk_raw = send_cmd(channel, "df -h | tail -1")

        cpu_usage = extract_cpu(cpu_raw)
        disk_usage = extract_disk(disk_raw)

        print("CPU:", cpu_usage, "%")
        print("DISK:", disk_usage, "%")

        if cpu_usage and cpu_usage > 80:
            with open(ALERT_LOG, "a") as f:
                f.write(f"[ALERT] High CPU: {cpu_usage}% at {time.ctime()}\n")
            print("⚠ CPU ALERT Written!")

        if disk_usage and disk_usage > 90:
            with open(ALERT_LOG, "a") as f:
                f.write(f"[ALERT] High DISK usage: {disk_usage}% at {time.ctime()}\n")
            print("⚠ DISK ALERT Written!")

        print("Waiting 5 seconds...\n")
        time.sleep(5)


if __name__ == "__main__":
    monitor()
