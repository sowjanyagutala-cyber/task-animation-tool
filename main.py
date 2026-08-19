import os
import shutil
from datetime import datetime


# -------------------------------------------------
# TASK AUTOMATION TOOL
# Automatic File Organization Project
# -------------------------------------------------

BASE_FOLDER = "Automation_Demo"


FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
    "Archives": [".zip", ".rar", ".7z"]
}


def get_category(filename):
    extension = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def create_demo_files():
    """
    Automatically creates a demo folder and sample files.
    User does not need to create anything manually.
    """

    os.makedirs(BASE_FOLDER, exist_ok=True)

    sample_files = [
        "photo.jpg",
        "document.pdf",
        "notes.txt",
        "song.mp3",
        "video.mp4",
        "data.xlsx",
        "unknown.xyz"
    ]

    for filename in sample_files:
        file_path = os.path.join(BASE_FOLDER, filename)

        if not os.path.exists(file_path):
            with open(file_path, "w") as file:
                file.write("Demo file created by Task Automation Tool.")


def organize_files():
    """
    Automatically organizes files into category folders.
    """

    print("\nStarting automatic file organization...")
    print("-" * 55)

    moved_count = 0

    for filename in os.listdir(BASE_FOLDER):

        source_path = os.path.join(BASE_FOLDER, filename)

        # Ignore folders
        if os.path.isdir(source_path):
            continue

        category = get_category(filename)

        category_folder = os.path.join(BASE_FOLDER, category)

        # Create category folder automatically
        os.makedirs(category_folder, exist_ok=True)

        destination_path = os.path.join(category_folder, filename)

        try:
            shutil.move(source_path, destination_path)

            print(f"SUCCESS: {filename} -> {category}/")
            moved_count += 1

        except Exception as error:
            print(f"ERROR: Could not move {filename}")
            print(error)

    print("-" * 55)
    print(f"Total files organized: {moved_count}")


def generate_report():
    """
    Generates an automatic report of organized files.
    """

    report_path = os.path.join(BASE_FOLDER, "automation_report.txt")

    with open(report_path, "w") as report:

        report.write("TASK AUTOMATION TOOL REPORT\n")
        report.write("=" * 40 + "\n")
        report.write(
            "Date and Time: "
            + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            + "\n\n"
        )

        total_files = 0

        for category in list(FILE_CATEGORIES.keys()) + ["Others"]:

            category_folder = os.path.join(BASE_FOLDER, category)

            if os.path.exists(category_folder):

                files = os.listdir(category_folder)

                if files:

                    report.write(f"{category}:\n")

                    for filename in files:
                        report.write(f"  - {filename}\n")
                        total_files += 1

                    report.write("\n")

        report.write(f"Total files organized: {total_files}\n")

    print("\nReport generated successfully!")
    print(f"Report file: {report_path}")


def show_result():

    print("\n" + "=" * 55)
    print("           AUTOMATION COMPLETED")
    print("=" * 55)

    print("\nCreated automatically:")
    print("1. Automation_Demo folder")
    print("2. Sample files")
    print("3. Category folders")
    print("4. Organized files")
    print("5. Automation report")

    print("\nFile categories:")

    for category in list(FILE_CATEGORIES.keys()) + ["Others"]:

        folder = os.path.join(BASE_FOLDER, category)

        if os.path.exists(folder):

            files = os.listdir(folder)

            print(f"\n{category}:")

            for filename in files:
                print(f"   - {filename}")

    print("\n" + "=" * 55)
    print("       TASK AUTOMATION TOOL SUCCESSFUL")
    print("=" * 55)


def main():

    print("\n" + "=" * 55)
    print("             TASK AUTOMATION TOOL")
    print("=" * 55)

    print("\nThis project automatically organizes files.")
    print("No manual folders or files are required.")

    # Step 1: Create demo files automatically
    print("\nStep 1: Creating demo files...")
    create_demo_files()
    print("Demo files created successfully.")

    # Step 2: Organize files
    print("\nStep 2: Organizing files...")
    organize_files()

    # Step 3: Generate report
    print("\nStep 3: Generating report...")
    generate_report()

    # Step 4: Show final result
    show_result()

    print("\nProject completed successfully! 🎉")
    print("You can close the program now.")


if __name__ == "__main__":
    main()