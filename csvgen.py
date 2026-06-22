import csv
import random

def generate_student_datasets():
    # Pools of names to generate randomized combinations
    first_names = [
        "John", "Mary", "Alex", "Blessie", "Joven", "Eugene", "Enegue", "Ville", 
        "Lhenson", "Grace", "Michael", "Sarah", "David", "Emma", "Daniel", 
        "Chloe", "Christian", "Hannah", "James", "Sophia", "Gabriel", "Angel"
    ]
    
    last_names = [
        "Smith", "Santos", "Reyes", "Cruz", "Aquino", "Villegas", "Apacible", 
        "Endaya", "Cantalejo", "Diaz", "Mendoza", "Castro", "Bautista", 
        "Garcia", "Del Rosario", "Gonzales", "Torres", "Flores", "Pascual"
    ]

    # Target record counts based on your project proposal
    dataset_configs = [
        {"filename": "students_30.csv", "size": 30},
        {"filename": "students_550.csv", "size": 550}
    ]

    for config in dataset_configs:
        filename = config["filename"]
        size = config["size"]
        
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Write headers matching your required input fields
            writer.writerow(["Name", "Grade"])
            
            for i in range(size):
                # Form a unique name sequence using random pools
                name = f"{random.choice(first_names)} {random.choice(last_names)} #{i+1}"
                
                # Simulating academic grades between 60.00 and 100.00 
                grade = round(random.uniform(60.0, 100.0), 2)
                
                writer.writerow([name, grade])
                
        print(f"Successfully generated '{filename}' with {size} records.")

if __name__ == "__main__":
    generate_student_datasets()