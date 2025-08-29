def read_and_modify_file(input_filename, output_filename):
    try:
        with open(input_filename, 'r') as infile:
            content = infile.readlines()

        # Modify the content (e.g., uppercase each line)
        modified_content = [line.upper() for line in content]

        with open(output_filename, 'w') as outfile:
            outfile.writelines(modified_content)

        print(f"Modified content has been written to '{output_filename}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found.")
    except IOError:
        print(f"Error: The file '{input_filename}' could not be read.")


def main():
    print("File Handling Task")

    # Ask the user for input file name
    input_filename = input("Enter the name of the input file ").strip()
    output_filename = "output.txt"

    read_and_modify_file(input_filename, output_filename)


if __name__ == "__main__":
    main()
