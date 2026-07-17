"""
Mini Project (W2): Student Management System
Functionality: Store student data in CSV file, Add/Delete/Search, save permanently
Skills: Data storage, file I/O, CRUD logic
"""

import csv
import os
from datetime import datetime


class StudentManagementSystem:
    def __init__(self, filename='students.csv'):
        """Initialize the Student Management System"""
        self.filename = filename
        self.students = []
        self.load_from_file()
    
    def load_from_file(self):
        """Load student data from CSV file"""
        if not os.path.exists(self.filename):
            print(f"Note: '{self.filename}' does not exist. Creating new file...")
            self.students = []
            return
        
        try:
            with open(self.filename, 'r', encoding='utf-8', newline='') as file:
                reader = csv.DictReader(file)
                self.students = [row for row in reader]
            print(f"Loaded {len(self.students)} student(s) from '{self.filename}'")
        except Exception as e:
            print(f"Error loading file: {e}")
            self.students = []
    
    def save_to_file(self):
        """Save student data to CSV file"""
        if not self.students:
            print("No students to save!")
            return False
        
        try:
            fieldnames = ['roll_number', 'name', 'marks']
            with open(self.filename, 'w', encoding='utf-8', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.students)
            print(f"Successfully saved {len(self.students)} student(s) to '{self.filename}'")
            return True
        except Exception as e:
            print(f"Error saving file: {e}")
            return False
    
    def add_student(self, roll_number, name, marks):
        """Add a new student"""
        # Check if student already exists
        if self.find_student_by_roll(roll_number):
            print(f"Student with roll number '{roll_number}' already exists!")
            return False
        
        # Validate inputs
        try:
            marks = float(marks)
            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100!")
                return False
        except ValueError:
            print("Marks must be a valid number!")
            return False
        
        student = {
            'roll_number': str(roll_number),
            'name': str(name),
            'marks': str(marks)
        }
        self.students.append(student)
        print(f"Student '{name}' (Roll: {roll_number}) added successfully!")
        self.save_to_file()
        return True
    
    def search_student(self, search_term):
        """Search for a student by name or roll number"""
        results = []
        for student in self.students:
            if (search_term.lower() in student['name'].lower() or 
                search_term == student['roll_number']):
                results.append(student)
        
        if results:
            print(f"\nSearch results for '{search_term}':")
            self.display_students(results)
            return results
        else:
            print(f"No students found matching '{search_term}'!")
            return None
    
    def find_student_by_roll(self, roll_number):
        """Find a student by roll number"""
        for student in self.students:
            if student['roll_number'] == str(roll_number):
                return student
        return None
    
    def delete_student(self, roll_number):
        """Delete a student by roll number"""
        student = self.find_student_by_roll(roll_number)
        if student:
            self.students.remove(student)
            print(f"Student '{student['name']}' (Roll: {roll_number}) deleted successfully!")
            self.save_to_file()
            return True
        else:
            print(f"Student with roll number '{roll_number}' not found!")
            return False
    
    def update_student(self, roll_number, name=None, marks=None):
        """Update a student's information"""
        student = self.find_student_by_roll(roll_number)
        if not student:
            print(f"Student with roll number '{roll_number}' not found!")
            return False
        
        if name:
            student['name'] = str(name)
        
        if marks is not None:
            try:
                marks = float(marks)
                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100!")
                    return False
                student['marks'] = str(marks)
            except ValueError:
                print("Marks must be a valid number!")
                return False
        
        print(f"Student (Roll: {roll_number}) updated successfully!")
        self.save_to_file()
        return True
    
    def display_students(self, students_list=None):
        """Display all or specific students"""
        if students_list is None:
            students_list = self.students
        
        if not students_list:
            print("No students to display!")
            return
        
        print(f"\n{'='*70}")
        print(f"{'Roll Number':<15} {'Name':<30} {'Marks':<10} {'Grade':<5}")
        print(f"{'='*70}")
        
        for student in students_list:
            roll = student['roll_number']
            name = student['name']
            marks = float(student['marks'])
            grade = self.calculate_grade(marks)
            print(f"{roll:<15} {name:<30} {marks:<10.2f} {grade:<5}")
        
        print(f"{'='*70}\n")
    
    def display_all_students(self):
        """Display all students"""
        if not self.students:
            print("No students in the system!")
            return
        
        print(f"\nTotal students: {len(self.students)}")
        self.display_students()
    
    def calculate_grade(self, marks):
        """Calculate grade based on marks"""
        if marks >= 90:
            return 'A'
        elif marks >= 80:
            return 'B'
        elif marks >= 70:
            return 'C'
        elif marks >= 60:
            return 'D'
        else:
            return 'F'
    
    def get_statistics(self):
        """Get statistics about students"""
        if not self.students:
            return None
        
        marks_list = [float(s['marks']) for s in self.students]
        
        stats = {
            'total_students': len(self.students),
            'average_marks': sum(marks_list) / len(marks_list),
            'highest_marks': max(marks_list),
            'lowest_marks': min(marks_list),
            'highest_scorer': max(self.students, key=lambda x: float(x['marks']))['name'],
            'lowest_scorer': min(self.students, key=lambda x: float(x['marks']))['name']
        }
        return stats
    
    def display_statistics(self):
        """Display statistics"""
        stats = self.get_statistics()
        
        if stats is None:
            print("No data available for statistics!")
            return
        
        print(f"\n{'='*50}")
        print("Student Statistics:")
        print(f"{'='*50}")
        print(f"Total Students:        {stats['total_students']}")
        print(f"Average Marks:         {stats['average_marks']:.2f}")
        print(f"Highest Marks:         {stats['highest_marks']:.2f} ({stats['highest_scorer']})")
        print(f"Lowest Marks:          {stats['lowest_marks']:.2f} ({stats['lowest_scorer']})")
        print(f"{'='*50}\n")
    
    def create_sample_data(self):
        """Create sample student data for testing"""
        sample_students = [
            {'roll_number': '101', 'name': 'Ashwin Kumar', 'marks': '85.5'},
            {'roll_number': '102', 'name': 'Priya Singh', 'marks': '92.0'},
            {'roll_number': '103', 'name': 'Rohit Patel', 'marks': '78.5'},
            {'roll_number': '104', 'name': 'Neha Sharma', 'marks': '88.0'},
            {'roll_number': '105', 'name': 'Vijay Kumar', 'marks': '75.5'}
        ]
        
        self.students = sample_students
        self.save_to_file()
        print(f"Created sample data with {len(sample_students)} students!")


def main():
    """Main function to run the Student Management System"""
    
    print("\n" + "="*50)
    print("  STUDENT MANAGEMENT SYSTEM")
    print("="*50 + "\n")
    
    sms = StudentManagementSystem()
    
    # Ask to create sample data if file is empty
    if not sms.students:
        create_sample = input("Create sample data? (yes/no): ").strip().lower()
        if create_sample == 'yes':
            sms.create_sample_data()
    
    while True:
        print("\n--- Main Menu ---")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Display All Students")
        print("6. Display Statistics")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            print("\n--- Add Student ---")
            roll = input("Enter roll number: ").strip()
            name = input("Enter name: ").strip()
            marks = input("Enter marks (0-100): ").strip()
            
            if roll and name and marks:
                sms.add_student(roll, name, marks)
            else:
                print("Please fill in all fields!")
        
        elif choice == '2':
            print("\n--- Search Student ---")
            search_term = input("Enter name or roll number: ").strip()
            if search_term:
                sms.search_student(search_term)
        
        elif choice == '3':
            print("\n--- Update Student ---")
            roll = input("Enter roll number: ").strip()
            name = input("Enter new name (leave blank to skip): ").strip()
            marks = input("Enter new marks (leave blank to skip): ").strip()
            
            sms.update_student(roll, name if name else None, marks if marks else None)
        
        elif choice == '4':
            print("\n--- Delete Student ---")
            roll = input("Enter roll number: ").strip()
            confirm = input(f"Are you sure you want to delete student with roll {roll}? (yes/no): ").strip().lower()
            if confirm == 'yes':
                sms.delete_student(roll)
        
        elif choice == '5':
            sms.display_all_students()
        
        elif choice == '6':
            sms.display_statistics()
        
        elif choice == '7':
            print("\nThank you for using Student Management System!")
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter a valid option.")


if __name__ == "__main__":
    main()
