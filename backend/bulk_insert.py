import requests

students = [
    {
        "name": "Tannu Rajput",
        "email": "tannu@example.com",
        "roll_no": 101,
        "department": "Computer Science",
        "course": "B.Tech",
        "year": 3,
        "college": "JP Institute"
    },
    {
        "name": "Ravi Sharma",
        "email": "ravi@example.com",
        "roll_no": 202,
        "department": "Information Technology",
        "course": "Information Technology",
        "year": 2,
        "college": "JP Institute"
    },
    {
        "name": "Anjali Mehra",
        "email": "anjali@example.com",
        "roll_no": 303,
        "department": "Mechanical Engineering",
        "course": "Mechanical Engineering",
        "year": 4,
        "college": "JP Institute"
    }
]

for student in students:
    response = requests.post("http://127.0.0.1:8000/students", json=student)
    if response.status_code == 200:
        print(f"✅ Student {student['name']} added successfully!")
    else:
        print(f"❌ Error adding {student['name']} | Status: {response.status_code}")
        print("Response:", response.json())
