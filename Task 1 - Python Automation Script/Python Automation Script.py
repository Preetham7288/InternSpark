import os
import shutil
import csv
import logging

# Configure logging
logging.basicConfig(
    filename="operations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Define paths for our demonstration
folder = input("Enter folder name: ")
input_file = os.path.join(folder, input("Enter file name: ") + ".txt")
csv_file = os.path.join(folder, input("Enter CSV file name: ") + ".csv")
moved_file = os.path.join(folder, input("Enter file where to move: ") + ".txt")


def setup_demo():
    """Creates a directory and sample files for automation demo."""
    try:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Created directory: {folder}")
            logging.info(f"Created directory: {folder}")

        # Writing to a Text File
        with open(input_file, 'w') as f:
            f.write("Hello, this is a sample text file for automation demo.")

        logging.info(f"Created text file: {input_file}")

        # Writing to a CSV File
        with open(csv_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Name', 'Status'])
            writer.writerow([1, 'Task_A', 'Completed'])
            writer.writerow([2, 'Task_B', 'Pending'])

        logging.info(f"Created CSV file: {csv_file}")

        print("Sample files created successfully.")
        logging.info("Sample files created successfully.")

    except Exception as e:
        print(f"Error during setup: {e}")
        logging.error(f"Error during setup: {e}")


def automate_files():
    """Demonstrates reading, renaming, and moving files with error handling."""
    try:
        # Reading the text file
        print("\n--- Reading File ---")
        with open(input_file, 'r') as f:
            content = f.read()
            print(f"Content read: {content}")

        logging.info(f"Read file: {input_file}")

        # Renaming/Moving a file
        print("\n--- Automating File Operations ---")
        if os.path.exists(input_file):
            shutil.move(input_file, moved_file)
            print(f"Moved and Renamed '{input_file}' to '{moved_file}'")
            logging.info(
                f"Moved and renamed file from {input_file} to {moved_file}"
            )

        # Reading from the CSV file
        print("\n--- Reading CSV Data ---")
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                print(f"Processing: {row['Name']} - {row['Status']}")
                logging.info(
                    f"Processed CSV row: {row['Name']} - {row['Status']}"
                )

    except FileNotFoundError:
        print("Error: The requested file was not found.")
        logging.error("File not found.")

    except PermissionError:
        print("Error: You do not have permission to access these files.")
        logging.error("Permission denied.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        logging.error(f"Unexpected error: {e}")

    finally:
        print("\nFile operation sequence completed.")
        logging.info("File operation sequence completed.")


# Execute the demo
setup_demo()
automate_files()

# Verification
if os.path.exists(folder):
    print(f"\nCurrent files in {folder}:")
    print(os.listdir(folder))
    logging.info(f"Listed files in directory: {folder}")