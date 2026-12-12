import csv
import argparse as ap

class EmptyCsvError(ValueError):
    pass

parser = ap.ArgumentParser()
parser.add_argument('--input', type=str, required=True, help='Path to the input CSV file')

args = parser.parse_args()

print("Telemetry Data Parser v1.0.0 \n\n")

filepath = args.input
try:
    with open(filepath, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        cnt = 0
        max = 0
        mean = 0
        for row in reader:
            cnt += 1
            if row["value"] != "":
                value = int(row["value"])
                mean += value
                if value > max:
                    max = value
        if cnt == 0:
            raise EmptyCsvError("No rows found in the CSV file.")
        else:
            mean = mean / cnt if cnt > 0 else 0
        print(f"Max value: {max}")
        print(f"Mean value: {mean}")
        print(f"Total rows: {cnt}")
except FileNotFoundError:
    print("Error: File not found.")
    raise SystemExit(1)
except EmptyCsvError as e:
    print(f"Error: {e}")
    raise SystemExit(2)
except KeyError:
    print("Error: 'value' column not found in the CSV file.")
    raise SystemExit(3)
except ValueError:
    print("Error: Invalid value in the 'value' column.")
    raise SystemExit(4)
except Exception as e:
    print(f"Error: {e}")
    raise SystemExit(5)
