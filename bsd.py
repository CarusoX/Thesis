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
                    num = int(line.split()[0])
                    cpp_set.add(num)
    except FileNotFoundError:
        print("Error: extracted_cpp.dat not found")
        return
    except ValueError as e:
        print(f"Error reading extracted_cpp.dat: {e}")
        return

    # Compare sets with tolerance
    tolerance = 200
    matching_count = 0
    non_matching_fortran = set()
    non_matching_cpp = set()

    # Check each Fortran value against C++ values
    for fortran_val in fortran_set:
        found_match = False
        for i in range(-tolerance, tolerance + 1):
            if (fortran_val + i) in cpp_set:
                matching_count += 1
                found_match = True
                break
        if not found_match:
            non_matching_fortran.add(fortran_val)

    # Check each C++ value against Fortran values
    for cpp_val in cpp_set:
        found_match = False
        for i in range(-tolerance, tolerance + 1):
            if (cpp_val + i) in fortran_set:
                matching_count += 1
                found_match = True
                break
        if not found_match:
            non_matching_cpp.add(cpp_val)

    # Report results
    if not non_matching_fortran and not non_matching_cpp:
        print("Sets match perfectly within tolerance!")
        print(f"Both files contain {len(fortran_set)} unique integers")
    else:
        print("Sets do not match within tolerance!")
        print(f"Fortran file has {len(fortran_set)} unique integers")
        print(f"C++ file has {len(cpp_set)} unique integers")
        print(f"Found {matching_count} matching values within tolerance of {tolerance}")
        
        # Find first element from fortran that's not in cpp within tolerance
        first_missing = None
        for num in fortran_list:
            found_match = False
            for cpp_val in cpp_set:
                if abs(num - cpp_val) <= tolerance:
                    found_match = True
                    break
            if not found_match:
                first_missing = num
                print(f"First element from extracted_fortran.dat not in cpp within tolerance: {num}")
                break
        
        # Create test_drop.dat with range from test.lvm
        if first_missing is not None:
            create_test_drop_file(first_missing)
        
        # Show statistics
        if non_matching_fortran:
            print(f"Total elements in Fortran but not in C++ (within tolerance): {len(non_matching_fortran)}")
        if non_matching_cpp:
            print(f"Total elements in C++ but not in Fortran (within tolerance): {len(non_matching_cpp)}")

def create_test_drop_file(first_point_not_in_cpp):
    """Create test_drop.dat with lines from drops_average.dat starting at first_point_not_in_cpp"""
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
        print(f"Range: lines {start_line + 1} to {end_line} from drops_average.dat")
        
    except FileNotFoundError:
        print("Error: drops_average.dat not found - cannot create test_drop.dat")
    except Exception as e:
        print(f"Error creating test_drop.dat: {e}")

if __name__ == "__main__":
    compare_files()