import pickle

class Student:
    def __init__(self, name, student_id, gpa):
        cleaned_name = str(name).strip()
        if not cleaned_name:
            raise ValueError('Student name cannot be empty.')
        cleaned_id = str(student_id).strip()
        if not cleaned_id:
            raise ValueError('Student ID cannot be empty.')
        if gpa < 0 or gpa > 4.0:
            raise ValueError('GPA must be between 0.0 and 4.0.')
        
        self.name = cleaned_name
        self.student_id = cleaned_id
        self.gpa = float(gpa)

    def __repr__(self):
        return f"Student(id='{self.student_id}', name='{self.name}', gpa={self.gpa})"

    def is_honors(self):
        return self.gpa >= 3.5

def save_students(student_list, filename='students.pkl'):
    if not isinstance(student_list, list):
        raise TypeError('student_list must be a list.')
    for s in student_list:
        if not isinstance(s, Student):
            raise TypeError("All items in student_list must be Student objects.")
    with open(filename, 'wb') as file:
        pickle.dump(student_list, file)
    
    
def load_students(filename='students.pkl'):
    try:
        with open(filename, 'rb') as file:
            data = pickle.load(file)
            return data
    except FileNotFoundError:
        return []


if __name__ == '__main__':
    test_file = 'test_students.pkl'

    #TEST 1: Happy Path
    #1. Arrange
    s1 = Student("Peter", "S001", 3.8)
    s2 = Student("Cecilia", "S002", 3.5)
    original_students = [s1, s2]
    
    #2. Act
    save_students(original_students, test_file)
    loaded_students = load_students(test_file)

    # 3. Assert: Verify data and methods survived intact
    assert len(loaded_students) == 2
    assert loaded_students[0].name == "Peter"
    assert loaded_students[0].is_honors() is True
    assert loaded_students[1].name == "Cecilia"
    assert loaded_students[1].gpa == 3.5
    assert loaded_students[1].is_honors() is True
    print("Test 1 (Save & Load): PASSED")  

    # TEST 2: Edge case (File does not exist)
    # 1. Arrange & 2. Act
    missing_file_result = load_students('non_existent_file.pkl')

    # 3. Assert: Must safely return an empty list
    assert missing_file_result == []
    print("Test 2 (Missing File): PASSED")

    # TEST 3: Error case (Invalid input to save_students)
    try:
        save_students("not_a_list", test_file)
        assert False, "Expected TypeError was not raised!"
    except TypeError:
        print("Test 3 (Invalid Input): PASSED")