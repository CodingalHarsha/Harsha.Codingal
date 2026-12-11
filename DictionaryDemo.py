Student_Data = {"id1":{"name":"David", "class": "V", "subject_interogation": "English, Math, Science"},
                "id2":{"name":"Surya", "class": "V", "subject_interogation": "English, Math, Science"},
                "id3":{"name":"David", "class": "V", "subject_interogation": "English, Math, Science"},
                "id4":{"name":"Sara", "class": "V", "subject_interogation": "English, Math, Science"}}

result = {}
seen_keys = []

for student_id, details in Student_Data.items():
    unique_key = (details["name"], details["class"], details["subject_interogation"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, " : ", v)