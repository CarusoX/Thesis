def create_test_drop_file(line_number: int):
    try:
        with open('drops_average.dat', 'r') as infile:
            lines = infile.readlines()
        
        # Calculate range: [first_point_not_in_cpp, first_point_not_in_cpp + 800]
        start_line = line_number - 1  # Convert to 0-based indexing
        end_line = start_line + 800
        
        # Make sure we don't go beyond the file
        if start_line < 0:
            start_line = 0
        if end_line > len(lines):
            end_line = len(lines)
        
        # Extract the range
        selected_lines = lines[start_line:end_line]
        
        # Write to test_drop.dat
        with open('manual_drop.dat', 'w') as outfile:
            outfile.writelines(selected_lines)
        
        print(f"Created test_drop.dat with {len(selected_lines)} lines")
        print(f"Range: lines {start_line + 1} to {end_line} from drops_average.dat")
        
    except FileNotFoundError:
        print("Error: drops_average.dat not found - cannot create test_drop.dat")
    except Exception as e:
        print(f"Error creating test_drop.dat: {e}")

if __name__ == "__main__":
    create_test_drop_file(int(input()))