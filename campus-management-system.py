import mysql.connector
mycon=mysql.connector.connect(host="localhost",user="root",password="root",database="campus")
mycursor=mycon.cursor(buffered=True)
class register:
    def __init__(self,id,name,classs,divivion):
        self.name=name
        self.id=id
        self.classs=classs
        self.division=division
        
print("==========================")
print("   SMART CAMPUS SYSTEM")
print("==========================")
while True:
    choice=(int)(input("1. Register\n2. Login\n3. Exit\nEnter Choice: "))
    print("")
    match choice:
        case 1:
            print("==== Register ====\n")
            id=(int)(input("Enter Student ID\t"))
            name=input("Enter Student Name\t")
            classs=input("Enter Class\t")
            division=input("Enter Division\t")
            reg=register(id,name,classs,division)
            print(f"Student Detail: Name: {name},\tID: {id},\tClass: {classs},\tDivision: {division}")
            mycursor.execute("insert into login(id,name,classs,division)values(%s,%s,%s,%s)",(id,name,classs,division))
            mycon.commit()
            print("Registration Successful !!!\n")
        case 3:
            print("Progam End !!!")
            print("Thank YOU")
            break
        case 2:
            flag=0
            print("==== LOGIN SYSTEM ====\n")
            while True:
                lch=(int)(input("1. Student Login\n2. Admin Login\n3. Exit\nEnter Choice: "))
                print("")
                if lch==1:
                    id=(int)(input("Enter Student ID\t"))
                    mycursor.execute("select * from login")
                    for i in mycursor:
                        if id==i[0]:
                            print("====================================")
                            print(f"   Student {i[1]} Logined !!!!")
                            print("=====================================")
                            sch=(int)(input("1. View Campus Facility\n2. Book\n3. Complain\n4. Service\n5. FeedBack\n6. Log Out\nEnter Choice: "))
                            print("\n")
                            match sch:
                                case 1:
                                    mycursor.execute("select * from teacher")
                                    data=mycursor.fetchall()
                                    if data==[]:
                                        print("List is Empty")
                                    for i in data:
                                        print(i)
                                    print("\n")
                                case 3:
                                    while True:
                                        cch=(int)(input("1. Complain \n2. Complain Status check\n3. Exit\nEnter Choice: "))
                                        print("\n")
                                        match cch:
                                            case 1:
                                                id=(int)(input("Enter Id Number\t"))
                                                name=input("Enter Name\t")
                                                comp=input("Enter Complain\t")
                                                status="Not Done"
                                                mycursor.execute("insert into complain(id,name,comp,status)values(%s,%s,%s,%s)",(id,name,comp,status))
                                                mycon.commit()
                                                print("Your Complain is successefully Submitted !!\n")
                                            case 2:
                                                id=(int)(input("Enter Id Number\t"))
                                                mycursor.execute("select comp,status from complain where id=%s",(id,))
                                                data=mycursor.fetchall()
                                                for i in data:
                                                    print("Your status and complain is:")
                                                    print(data,"\n")

                                            case 3:
                                                print("Log Out !!\n")
                                                break
                                case 2:
                                    print("== Library Books ==\n")
                                    mycursor.execute("select name from book")
                                    data=mycursor.fetchall()
                                    
                                    print(data,"\n")
                                case 4:
                                    print("== College Service ==\n")
                                    mycursor.execute("select * from service")
                                    data=mycursor.fetchall()
                                    for i in data:
                                        print(i)
                                    print("\n")
                                case 5:
                                    id=(int)(input("Enter Id Number\t"))
                                    name=input("Enter Name\t")
                                    feedback=input("Enter Your Feedback\t")
                                    mycursor.execute("insert into feedback(id,name,feedback)values(%s,%s,%s)",(id,name,feedback))
                                    mycon.commit()
                                    print("Your Feedback is successefully Submitted !!\n")
                                case 6:
                                    print("Log Out !!\n")
                                    break
                                case _:
                                    print("Enter Valid Input\n")
                                    
                                                         
                            
                            flag=1
                elif lch==2:
                    id=(int)(input("Enter Admin ID\t"))
                    mycursor.execute("select * from login")
                    data=mycursor.fetchall()
                    for i in data:
                        if id==i[0]:
                            print("===================================")
                            print(f"    Admin {i[1]} Logined !!!!")
                            print("===================================")
                            tch=(int)(input("1. Student Manage\n2. Teacher Manage\n3. Complain Manage\n4. Service Manage\n5. FeedBack Manage\n6. Book Manage\n7. Log Out\nEnter Choice: "))
                            print("\n")
                            match tch:
                                case 2:
                                    while True:
                                        ttch=(int)(input("1. Add Teacher\n2. Remove Teacher\n3. Display Teachers\n4. Exit\nEnter Choice: "))
                                        print("")
                                        match ttch:
                                            case 1:
                                                idd=(int)(input("Enter Teacher ID\t"))
                                                name=input("Enter Teacher Name\t")
                                                subject=input("Enter Subject\t")
                                                mycursor.execute("insert into teacher(idd,name,subject)values(%s,%s,%s)",(idd,name,subject))
                                                mycon.commit()
                                                print(f"Teacher {name} is Successfully!!!\n")
                                            case 2:
                                                idd=(int)(input("Enter Teacher ID\t"))
                                                mycursor.execute("delete from teacher where idd=%s",(idd,))
                                                mycon.commit()
                                                print(f"Teacher is Successfully Removed !!!\n")
                                            case 3:
                                                mycursor.execute("select * from teacher")
                                                data=mycursor.fetchall()
                                                for i in data:
                                                    print(i)
                                                print("")
                                            case 4:
                                                print("Log Out !!\n")
                                                break
                                case 1:
                                    while True:
                                        ssch=(int)(input("1. Add Student\n2. Remove Student\n3. Display Display\n4. Exit\nEnter Choice: "))
                                        print("\n")
                                        match ssch:
                                            case 1:
                                                id=(int)(input("Enter Student ID\t"))
                                                name=input("Enter Student Name\t")
                                                classs=input("Enter Class\t")
                                                division=input("Enter Division\t")
                                                reg=register(id,name,classs,division)
                                                print(f"Student Detail: Name: {name},\tID: {id},\tClass: {classs},\tDivision: {division}")
                                                mycursor.execute("insert into login(id,name,classs,division)values(%s,%s,%s,%s)",(id,name,classs,division))
                                                mycon.commit()
                                                print(f"Student {name} is Successfully!!!\n")
                                            case 2:
                                                id=(int)(input("Enter Student ID\t"))
                                                mycursor.execute("delete from login where id=%s",(id,))
                                                mycon.commit()
                                                print(f"Student is Successfully Removed !!!\n")
                                            case 3:
                                                mycursor.execute("select * from login")
                                                data=mycursor.fetchall()
                                                if data==[]:
                                                    print("List is Empty")
                                                for i in data:
                                                    print(i)
                                                print("")
                                            case 4:
                                                print("Log Out !!\n")
                                                break
                                case 3:
                                    while True:
                                        cch=(int)(input("1. Complain Check\n2. Complain Status\n3. Exit\nEnter Choice: "))
                                        print("\n")
                                        match cch:
                                            case 1:
                                                mycursor.execute("select * from complain")
                                                data=mycursor.fetchall()
                                                if data==[]:
                                                    print("List is Empty")
                                                for i in data:
                                                    print(i)
                                                print("")
                                            case 2:
                                                id=(int)(input("Enter Student ID\t"))
                                                status=input("Enter Status\t")
                                                mycursor.execute("update complain set status=%s where id=%s",(status,id))
                                                mycon.commit()
                                                print(f"Complain Status Successfully added !!!\n")
                                            
                                            case 3:
                                                print("Log Out !!\n")
                                                break
                                            case _:
                                                print("Enter valid Input\n")
                                case 4:
                                    while True:
                                        sch=(int)(input("1. Service Check\n2. Service Add\n3. Service Alot\n4. Remove Service\n5. Exit\nEnter Choice: "))
                                        print("\n")
                                        match sch:
                                            case 1:
                                                mycursor.execute("select * from service")
                                                data=mycursor.fetchall()
                                                if data==[]:
                                                    print("Service List is Empty")
                                                for i in data:
                                                    print(i)
                                                print("")
                                            case 2:
                                                name=input("Enter service Name\t")
                                                charge=(int)(input("Enter Service Charge\t"))
                                                status="Not Aloted"
                                                mycursor.execute("insert into service(name,charge,status)values(%s,%s,%s)",(name,charge,status))
                                                mycon.commit()
                                                print("Service is Successfully added !!!\n")
                                            
                                            case 3:
                                                flag=1
                                                name=input("Enter service Name\t")
                                                
                                                if flag==1:
                                                    status="Aloted"
                                                    mycursor.execute("update service set status=%s where name=%s",(status,name))
                                                    mycon.commit()
                                                    print(f"Service is Successfully aloted to {name} !!!\n")
                                            case 4:
                                                name=input("Enter service Name\t")
                                                mycursor.execute("delete from service where name=%s",(name,))
                                                mycon.commit()
                                                print(f"Service {name} is Deleted !!\n")
                                            case 5:
                                                print("Log Out !!\n")
                                                break
                                            case _:
                                                print("Enter valid Input\n")
                                case 5:
                                    print("====  Feedback List  ====\n") 
                                    mycursor.execute("select * from feedback")  
                                    feedbackk=mycursor.fetchall()
                                    for i in feedbackk:
                                        print(i) 
                                    print("\n")
                                case 7:
                                    print("Log Out !!\n")
                                    break
                                case 6:
                                    print("==== Library Book Management ====\n")
                                    while True:
                                        sch=(int)(input("1. Book Check\n2. Book Add\n3. Remove Book\n4. Exit\nEnter Choice: "))
                                        print("\n")
                                        match sch:
                                            case 1:
                                                mycursor.execute("select * from book")
                                                data=mycursor.fetchall()
                                                if data==[]:
                                                    print("No Book Is Avalible in Library")
                                                for i in data:
                                                    print(i)
                                                print("")
                                            case 2:
                                                name=input("Enter Book Name\t")
                                                status="Not Aloted"
                                                mycursor.execute("insert into book(name,status)values(%s,%s)",(name,status))
                                                mycon.commit()
                                                print("Book is Successfully added !!!\n")
                                            case 3:
                                                name=input("Enter Book Name\t")
                                                mycursor.execute("delete from book where name=%s",(name,))
                                                mycon.commit()
                                                print(f"Book {name} is Deleted !!\n")
                                            case 4:
                                                print("Log Out !!\n")
                                                break
                                            case _:
                                                print("Enter valid Input\n")
                                    
                elif lch==3:
                    
                    print("Progam End")
                    print("Thank YOU\n")
                    break
               
                
            
            
