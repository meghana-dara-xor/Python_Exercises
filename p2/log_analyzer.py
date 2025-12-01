import re

def analyze_logs(log_file):
    pattern = re.compile(r"\b(DEBUG|ERROR|CRITICAL)\b")

    debug_file = open("debug.log", "w")
    error_file = open("error.log", "w")
    critical_file = open("critical.log", "w")

    try:
        with open(log_file, "r") as file:
            for line in file:
                match = pattern.search(line)
                if match:
                    level = match.group(1)

                    if level == "DEBUG":
                        debug_file.write(line)

                    elif level == "ERROR":
                        error_file.write(line)

                    elif level == "CRITICAL":
                        critical_file.write(line)

        print("Log files created: debug.log, error.log, critical.log")

    except FileNotFoundError:
        print("Error: Log file not found.")

    except Exception as e:
        print(f"Unexpected error: {e}")

    finally:
        debug_file.close()
        error_file.close()
        critical_file.close()

analyze_logs("feature.log")
