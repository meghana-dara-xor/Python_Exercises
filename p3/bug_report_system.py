class Bug:
    def __init__(self, bug_id, title, description, severity, status="Open"):
        self.bug_id = bug_id
        self.title = title
        self.description = description
        self.severity = severity
        self.status = status

    def validate_report(self):
        missing_fields = []

        if self.title.strip() == "":
            missing_fields.append("title")
        if self.description.strip() == "":
            missing_fields.append("description")
        if self.severity.strip() == "":
            missing_fields.append("severity")

        if missing_fields:
            missing = ", ".join([f"'{x}'" for x in missing_fields])
            return f"Error: The bug report is missing data in the following field(s): {missing}."
        else:
            return "VALID"


def read_bug_data(file_path):
    data_list = []
    
    try:
        with open(file_path, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    data_list.append(parts)
    except FileNotFoundError:
        print("Error: Input file not found.")

    return data_list


def process_and_save_report(data_list, output_file):
    with open(output_file, "w") as f:
        for entry in data_list:
            bug_id, title, description, severity = entry
            
            bug = Bug(bug_id, title, description, severity)
            result = bug.validate_report()

            f.write(f"Bug ID {bug_id}: {result}\n")

    print(f"Validation completed. Results saved to {output_file}")


if __name__ == "__main__":
    input_file = "bugs.txt"
    output_file = "bug_report_output.txt"

    bug_data = read_bug_data(input_file)
    process_and_save_report(bug_data, output_file)
