#!/usr/bin/env python3

def compare_files():
    # Read extracted_fortran.dat
    try:
        with open('extracted_fortran.dat', 'r') as f:
            fortran_set = set()
            fortran_list = []  # Keep order for finding first missing element
            for line in f:
                line = line.strip()
                if line:  # Skip empty lines
                    num = int(line.split()[0])
                    fortran_set.add(num)
                    fortran_list.append(num)
    except FileNotFoundError:
        print("Error: extracted_fortran.dat not found")
        return
    except ValueError as e:
        print(f"Error reading extracted_fortran.dat: {e}")
        return

    # Read extracted_cpp.dat
    try:
        with open('extracted_cpp.dat', 'r') as f:
            cpp_set = set()
            for line in f:
                line = line.strip()
                if line:  # Skip empty lines
                    num = int(line)
                    cpp_set.add(num)
    except FileNotFoundError:
        print("Error: extracted_cpp.dat not found")
        return
    except ValueError as e:
        print(f"Error reading extracted_cpp.dat: {e}")
        return

    # Compare sets
    if fortran_set == cpp_set:
        print("Sets match perfectly!")
        print(f"Both files contain {len(fortran_set)} unique integers")
    else:
        print("Sets do not match!")
        print(f"Fortran file has {len(fortran_set)} unique integers")
        print(f"C++ file has {len(cpp_set)} unique integers")
        
        # Find first element from fortran that's not in cpp
        first_missing = None
        for num in fortran_list:
            if num not in cpp_set:
                first_missing = num
                print(f"First element from extracted_fortran.dat not in cpp: {num}")
                break
        
        # Create test_drop.dat with range from test.lvm
        if first_missing is not None:
            create_test_drop_file(first_missing)
        
        # Optional: show some statistics
        missing_in_cpp = fortran_set - cpp_set
        missing_in_fortran = cpp_set - fortran_set
        
        if missing_in_cpp:
            print(f"Total elements in Fortran but not in C++: {len(missing_in_cpp)}")
        if missing_in_fortran:
            print(f"Total elements in C++ but not in Fortran: {len(missing_in_fortran)}")

def create_test_drop_file(first_point_not_in_cpp):
    """Create test_drop.dat with lines from test.lvm starting at first_point_not_in_cpp"""
    try:
        with open('drops_average.dat', 'r') as infile:
            lines = infile.readlines()
        
        # Calculate range: [first_point_not_in_cpp, first_point_not_in_cpp + 800]
        start_line = first_point_not_in_cpp - 1  # Convert to 0-based indexing
        end_line = start_line + 800
        
        # Make sure we don't go beyond the file
        if start_line < 0:
            start_line = 0
        if end_line > len(lines):
            end_line = len(lines)
        
        # Extract the range
        selected_lines = lines[start_line:end_line]
        
        # Write to test_drop.dat
        with open('test_drop.dat', 'w') as outfile:
            outfile.writelines(selected_lines)
        
        print(f"Created test_drop.dat with {len(selected_lines)} lines")
        print(f"Range: lines {start_line + 1} to {end_line} from test.lvm")
        
    except FileNotFoundError:
        print("Error: test.lvm not found - cannot create test_drop.dat")
    except Exception as e:
        print(f"Error creating test_drop.dat: {e}")

if __name__ == "__main__":
    compare_files()