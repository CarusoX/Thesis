#!/usr/bin/env python3

def compare_files(file1, file2, eps=1e-5):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        line_num = 1
        for line1, line2 in zip(f1, f2):
            # Read first 3 columns from test-prom.dat
            cols1 = line1.strip().split()[:3]
            v1 = [float(cols1[0]), float(cols1[1]), float(cols1[2])]
            
            # Read first 3 columns from drops_average.dat and multiply first column by 5000
            cols2 = line2.strip().split()[:3]
            v2 = [float(cols2[0]) * 5000 + 1, float(cols2[1]), float(cols2[2])]
            
            # Compare values with epsilon
            for i in range(1, 3):
                if abs(v1[i] - v2[i]) > eps:
                    print(f"\nDifference found at line {line_num}:")
                    print(f"test-prom.dat: {v1}")
                    print(f"drops_average.dat (after multiplication): {v2}")
                    print(f"Difference: {abs(v1[i] - v2[i])}")
                    raise ValueError(f"Difference found at line {line_num}")
            
            line_num += 1

if __name__ == "__main__":
    compare_files('test-prom.dat', 'drops_average.dat')