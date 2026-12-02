employee_1 = {"Python", "SQL", "AWS", "Docker"}
employee_2 = {"Python", "Java", "SQL", "Azure"}

common_skills=employee_1.intersection(employee_2)
#print(common_skills)

A_sym_diff_B=employee_1.symmetric_difference(employee_2)
#print(A_sym_diff_B)


skills = ["Python", "SQL", "Python", "AWS", "SQL", "Docker", "AWS"]
Unique_skills=sorted(set(skills))
#print(Unique_skills)
#print(len(Unique_skills))


def Retain_Skills(skills):
    Unique_skills=[]
    for skill in skills:
        if skill not in Unique_skills:
            Unique_skills.append(skill)
    return Unique_skills

#print(Retain_Skills(skills))

python_skills = {"Python", "Django", "FastAPI", "SQL"}
data_skills = {"Python", "SQL", "Pandas", "NumPy"}
cloud_skills = {"AWS", "Docker", "Kubernetes"}

common_skills=python_skills.intersection(data_skills)
unique_skills=python_skills.union(data_skills).union(cloud_skills)
python_minus_data_skills=python_skills.difference(data_skills)


print(common_skills)
print(unique_skills)
print(python_minus_data_skills)