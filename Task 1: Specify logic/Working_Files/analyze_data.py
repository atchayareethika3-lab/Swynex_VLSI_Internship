import csv
file_path = "working_files/practice-data_working.csv"
with open(file_path,"r",newline="") as file:
    reader = csv.DictReader(file)

    print("Case ID | Expected | Calculated | Result")
    print("----------------------------------------")

    for row in reader:

        calculated_output = int(
            row["reset"]=="0"
            and row["enable"]=="1"
            and row["input_a"]=="1"
            and row["input_b"]=="1"
            )

        expected_output = int(row["expected_output"])

        if calculated_output == expected_output:
            result = "Pass"
        else:
            result ="Fail"

        print(
            row["case_id"]," | ",
            expected_output," | ",
            calculated_output," | ",
            result
        )