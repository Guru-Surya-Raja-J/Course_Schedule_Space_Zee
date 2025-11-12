def canFinish(numCourses, prerequisites):

    what_unlocks = [[] for _ in range(numCourses)]

    prereq_count = [0] * numCourses

    for course, prereq in prerequisites:
        what_unlocks[prereq].append(course) 
        prereq_count[course] += 1         
        
    to_do_list = []
    for i in range(numCourses):
        if prereq_count[i] == 0:
            to_do_list.append(i)
            
    courses_taken = 0
    current_course_index = 0 
    

    
    while current_course_index < len(to_do_list):
        finished_course = to_do_list[current_course_index]
        current_course_index += 1 
        courses_taken += 1
     
        for next_course in what_unlocks[finished_course]:
            
        
            prereq_count[next_course] -= 1

            if prereq_count[next_course] == 0:
                to_do_list.append(next_course)
        
    return courses_taken == numCourses

numCourses_input = int(input("Enter total number of courses: "))
numPrereqs_input = int(input("Enter number of prerequisite rules: "))

prereqs_list = []

print(f"Enter the {numPrereqs_input} rules (e.g., '1 0' means take 0 before 1):")

for _ in range(numPrereqs_input):
    try:
       
        course, prereq = map(int, input().split())
        prereqs_list.append([course, prereq])
    except ValueError:
        print("Invalid input. Please enter two numbers separated by a space.")

if len(prereqs_list) == numPrereqs_input:
    result = canFinish(numCourses_input, prereqs_list)
    print(f"Can you finish all courses? {result}")