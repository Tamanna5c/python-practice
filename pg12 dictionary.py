student = {"name":"tanu","roll_no" : 5 , "course":"MCA"}
print(student)
student.update({"marks":80}) # added new key
student.update({"course": "BCA"}) # update course
print(student)
student.pop("name")# remove a specific key value pair
print(student)