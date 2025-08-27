#File handling system that accepts and modifies a user-provided file 
def read_and_modify_file(input_filename, output_filename):
    try:
        # Read the file content
        with open(input_filename, 'r') as input_file:
            content = input_file.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)

        print(f"File '{input_filename}' successfully read and modified content written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_filename}' or write '{output_filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Ask user for input filename
input_filename = input("Enter the name of the file to read: ")
output_filename = "modified_" + input_filename  # New file name

read_and_modify_file(input_filename, output_filename)
