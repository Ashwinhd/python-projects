"""
Assignment 3: JSON File Reader
Functionality: Load JSON data and print formatted output
"""

import json
import os


class JSONFileReader:
    def __init__(self, filepath):
        """Initialize the JSON file reader"""
        self.filepath = filepath
        self.data = None
    
    def file_exists(self):
        """Check if the file exists"""
        return os.path.exists(self.filepath)
    
    def read_json(self):
        """Read and parse JSON file"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                self.data = json.load(file)
            print(f"Successfully loaded JSON from '{self.filepath}'")
            return True
        except FileNotFoundError:
            print(f"Error: File '{self.filepath}' not found!")
            return False
        except json.JSONDecodeError:
            print(f"Error: File '{self.filepath}' is not valid JSON!")
            return False
        except Exception as e:
            print(f"Error reading file: {e}")
            return False
    
    def print_formatted(self, indent=2):
        """Print the JSON data in a formatted way"""
        if self.data is None:
            print("No data to display. Please read a JSON file first.")
            return
        
        try:
            formatted_json = json.dumps(self.data, indent=indent, ensure_ascii=False)
            print(f"\n{'='*60}")
            print("JSON Content:")
            print(f"{'='*60}")
            print(formatted_json)
            print(f"{'='*60}\n")
        except Exception as e:
            print(f"Error formatting JSON: {e}")
    
    def print_pretty(self):
        """Print JSON with pretty formatting and colors (basic version)"""
        if self.data is None:
            print("No data to display. Please read a JSON file first.")
            return
        
        self._print_dict(self.data)
    
    def _print_dict(self, obj, indent=0):
        """Recursively print dictionary/list objects"""
        if isinstance(obj, dict):
            for key, value in obj.items():
                print("  " * indent + f"'{key}':", end=" ")
                if isinstance(value, (dict, list)):
                    print()
                    self._print_dict(value, indent + 1)
                else:
                    print(repr(value))
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                if isinstance(item, (dict, list)):
                    print("  " * indent + f"[{i}]:")
                    self._print_dict(item, indent + 1)
                else:
                    print("  " * indent + f"[{i}]: {repr(item)}")
    
    def get_data(self):
        """Get the parsed JSON data"""
        return self.data
    
    def search_key(self, key):
        """Search for a specific key in the JSON data"""
        if self.data is None:
            print("No data loaded. Please read a JSON file first.")
            return None
        
        def search_recursive(obj, search_key):
            results = []
            if isinstance(obj, dict):
                if search_key in obj:
                    results.append(obj[search_key])
                for value in obj.values():
                    results.extend(search_recursive(value, search_key))
            elif isinstance(obj, list):
                for item in obj:
                    results.extend(search_recursive(item, search_key))
            return results
        
        results = search_recursive(self.data, key)
        if results:
            print(f"\nSearch results for key '{key}':")
            for i, result in enumerate(results, 1):
                print(f"{i}. {result}")
            return results
        else:
            print(f"Key '{key}' not found in JSON data.")
            return None
    
    def get_statistics(self):
        """Get statistics about the JSON data"""
        if self.data is None:
            return None
        
        stats = {
            'type': type(self.data).__name__,
            'keys_count': len(self.data) if isinstance(self.data, dict) else 'N/A',
            'items_count': len(self.data) if isinstance(self.data, list) else 'N/A'
        }
        return stats
    
    def print_statistics(self):
        """Print statistics about the JSON data"""
        stats = self.get_statistics()
        if stats is None:
            print("No data to analyze.")
            return
        
        print(f"\n{'='*40}")
        print("JSON Statistics:")
        print(f"{'='*40}")
        print(f"Root Type: {stats['type']}")
        if stats['type'] == 'dict':
            print(f"Number of Keys: {stats['keys_count']}")
        elif stats['type'] == 'list':
            print(f"Number of Items: {stats['items_count']}")
        print(f"{'='*40}\n")


def create_sample_json():
    """Create a sample JSON file for testing"""
    sample_data = {
        "students": [
            {
                "id": 1,
                "name": "Ashwin",
                "age": 20,
                "marks": 85,
                "subjects": ["Python", "JavaScript", "SQL"]
            },
            {
                "id": 2,
                "name": "Priya",
                "age": 19,
                "marks": 92,
                "subjects": ["Python", "C++", "Web Dev"]
            },
            {
                "id": 3,
                "name": "Rohit",
                "age": 21,
                "marks": 78,
                "subjects": ["Java", "Python", "Database Design"]
            }
        ],
        "class": "Computer Science",
        "semester": 3
    }
    
    with open('sample.json', 'w', encoding='utf-8') as file:
        json.dump(sample_data, file, indent=2, ensure_ascii=False)
    print("Sample file 'sample.json' created successfully!")


def main():
    """Main function to run the JSON File Reader application"""
    
    print("--- JSON File Reader ---\n")
    
    # Option to create a sample file
    create_sample = input("Do you want to create a sample JSON file? (yes/no): ").strip().lower()
    if create_sample == 'yes':
        create_sample_json()
    
    while True:
        filepath = input("\nEnter the JSON file path (or 'exit' to quit): ").strip()
        
        if filepath.lower() == 'exit':
            print("Thank you for using JSON File Reader. Goodbye!")
            break
        
        if not filepath:
            print("Please enter a valid file path!")
            continue
        
        reader = JSONFileReader(filepath)
        
        if not reader.file_exists():
            print(f"File '{filepath}' does not exist!")
            continue
        
        if not reader.read_json():
            continue
        
        # Display options
        while True:
            print("\n--- JSON Reader Menu ---")
            print("1. Print Formatted JSON")
            print("2. Print Pretty JSON")
            print("3. Search Key")
            print("4. Print Statistics")
            print("5. Load Another File")
            print("6. Exit")
            
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                reader.print_formatted()
            elif choice == '2':
                print()
                reader.print_pretty()
            elif choice == '3':
                key = input("Enter the key to search: ").strip()
                reader.search_key(key)
            elif choice == '4':
                reader.print_statistics()
            elif choice == '5':
                break
            elif choice == '6':
                print("Thank you for using JSON File Reader. Goodbye!")
                return
            else:
                print("Invalid choice! Please enter a valid option.")


if __name__ == "__main__":
    main()
