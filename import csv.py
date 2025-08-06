import csv
import argparse
import heapq
from tqdm import tqdm

def sort_csv(input_file, output_file, column, secondary_column=None, ascending=True, delimiter=','):
    """
    Sorts a CSV file by a specified column and writes the sorted data to a new file.

    Args:
        input_file (str): Path to the input CSV file.
        output_file (str): Path to the output sorted CSV file.
        column (str or int): Column name or index to sort by.
        secondary_column (str or int, optional): Secondary column to sort by. Defaults to None.
        ascending (bool, optional): Sort in ascending order if True, descending if False. Defaults to True.
        delimiter (str, optional): Delimiter used in the CSV file. Defaults to ','.
    """
    with open(input_file, 'r', newline='') as infile, open(output_file, 'w', newline='') as outfile:
        reader = csv.reader(infile, delimiter=delimiter)
        writer = csv.writer(outfile, delimiter=delimiter)

        # Read header row and write to output file
        header = next(reader)
        writer.writerow(header)
        
        # Get index of sort column(s)
        if isinstance(column, str):
            sort_index = header.index(column)
        else:
            sort_index = column
        
        if secondary_column:
            if isinstance(secondary_column, str):
                secondary_sort_index = header.index(secondary_column)
            else:
                secondary_sort_index = secondary_column
        else:
            secondary_sort_index = None

        # Initialize list to store rows
        rows = []

        # Read rows and store in list
        for row in tqdm(reader, desc="Reading rows", unit="rows"):
            try:
                # Convert sort column to appropriate data type
                sort_key = row[sort_index]
                if sort_key.isdigit():
                    sort_key = int(sort_key)
                elif sort_key.replace('.', '', 1).isdigit():
                    sort_key = float(sort_key)
                
                # Convert secondary sort column to appropriate data type (if applicable)
                if secondary_sort_index is not None:
                    secondary_sort_key = row[secondary_sort_index]
                    if secondary_sort_key.isdigit():
                        secondary_sort_key = int(secondary_sort_key)
                    elif secondary_sort_key.replace('.', '', 1).isdigit():
                        secondary_sort_key = float(secondary_sort_key)
                else:
                    secondary_sort_key = None
                
                # Append tuple of sort key(s) and row to list  
                rows.append((sort_key, secondary_sort_key, row))
            except (IndexError, ValueError):
                # Skip rows with missing or invalid data
                continue

        # Sort rows using heapq
        if ascending:
            heapq.heapify(rows)
        else:
            heapq._heapify_max(rows)

        # Write sorted rows to output file  
        while rows:
            if ascending:
                _, _, row = heapq.heappop(rows)
            else:  
                _, _, row = heapq._heappop_max(rows)
            writer.writerow(row)

def main():
    parser = argparse.ArgumentParser(description="Sort CSV files efficiently")
    parser.add_argument("input_file", help="Path to the input CSV file")
    parser.add_argument("output_file", help="Path to the output sorted CSV file")
    parser.add_argument("--column", required=True, help="Column name or index to sort by")
    parser.add_argument("--secondary", help="Secondary column to sort by")
    parser.add_argument("--ascending", action="store_true", help="Sort in ascending order")
    parser.add_argument("--descending", action="store_true", help="Sort in descending order")
    parser.add_argument("--delimiter", default=",", help="Delimiter used in CSV file")
    
    args = parser.parse_args()
    
    # Handle ascending/descending order logic
    ascending = args.ascending or not args.descending
    
    # Call sort_csv function with provided arguments
    sort_csv(args.input_file, args.output_file, args.column, args.secondary, ascending, args.delimiter)

if __name__ == "__main__":
    main()