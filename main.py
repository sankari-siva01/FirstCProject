print("====STUDENT MANAGEMENT SYSTEM====")
print('''1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Exit''')
l=[]
def add():
    for i in range(n):
        d={}
        name=input('enter the student name:')
        age=int(input('enter the student age:'))
        department=input('enter the student department:')
        d['name']=name
        d['age']=age
        d['department']=department
        l.append(d)
x='yes'
while x=='yes':
    found = False
    D=False
    choice=int(input('enter ur choice 1-5:'))
    if choice==1:
        n=int(input('enter number students:'))
        add()
    elif choice==2:
        for i in l:
            print(i)
        print('--------------------')
    elif choice==3:
        name=input('enter the student name:')
        if len(l)==0:
                print('no students record!')
        for i in l:
             if i['name']==name:
                print('student found!')
                print(i)
                found = True
        if found==False:
            print('not found!')
    elif choice==4:
        name=input('enter the student name to be deleted:')
        if len(l)==0:
                print('no students record!')
        for i in l:
            if i['name']==name:
                l.remove(i)
                print('deleted successfully!')
                D=True
        if D==False:
            print('not found!')
    elif choice==5:
        print('ended!')
        break
    else:
        print('enter the valid option!')
    x=input('do u want to continue?(yes or no):')
        

