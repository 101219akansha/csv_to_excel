import pandas as pd
import argparse
import logging
import sys
import os

# ---------- Logging ----------
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# ---------- Main Function ----------
def csv_to_excel(input_file, output_file):
    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            logging.error("Input file does not exist")
            sys.exit(1)

        # Read CSV
        logging.info("Reading CSV file...")
        df = pd.read_csv(input_file)

        # Handle missing values
        logging.info("Handling missing values...")
        df.fillna("NA", inplace=True)

        # Date parsing
        if "Join Date" in df.columns:
            logging.info("Parsing 'Join Date' column...")
            df["Join Date"] = pd.to_datetime(df["Join Date"], errors="coerce")

        # Rename columns
        logging.info("Renaming columns...")
        df.rename(columns={
            "Name": "name",
            "Age": "age",
            "Join Date": "join_date",
            "Salary": "salary"
        }, inplace=True)

        # Show data in terminal
        logging.info("Final DataFrame preview:")
        print(df)

        # Export to Excel
        logging.info(f"Exporting to Excel: {output_file}")
        df.to_excel(output_file, index=False)

        # Auto open Excel file (Windows)
        try:
            os.startfile(output_file)
        except Exception as e:
            logging.warning(f"Could not auto-open Excel: {e}")

        logging.info("Excel file created and opened successfully!")

    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty")
    except pd.errors.ParserError:
        logging.error("Invalid CSV format")
    except PermissionError:
        logging.error("Permission denied: Close the Excel file if it's open or choose a different output filename")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")

# ---------- CLI ----------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CSV → Excel Converter")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to output Excel file")

    args = parser.parse_args()
    csv_to_excel(args.input, args.output)
