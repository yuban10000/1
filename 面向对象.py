from datetime import datetime
class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
class Student(Person):
    count = 0 #计数器
    def __init__(self,name,age,gender):
        super().__init__(name,age,gender)
        # Person.__init__(self,name,age,gender)
        Student.count+=1
        self.stu_id =f"{datetime.now().year}{Student.count:03d}"
        self.scores ={}
    def add_scores(self,subject,score):
        self.scores[subject]=score
    def score_avg(self):
        if not self.scores:
            return 0
        else:
            avg=sum(self.scores.values())/len(self.scores)
            return avg
    def __str__(self):
        return (f"学号:{self.stu_id} 姓名:{self.name} 年龄:{self.age} "
                f"性别:{self.gender} 成绩:{self.scores}")



class Manager:
    def __init__(self):
        self.stu_list =[]
    def add_stu(self):
        name=input("请输入姓名")
        age=int(input("请输入年龄"))
        gender=input("请输入性别")
        stu=Student(name,age,gender)
        self.stu_list.append(stu)
        print(f"{name}已添加,学号是{stu.stu_id}")
    def del_stu(self):
        sid=input("请输入学号")
        for i in self.stu_list:
            if i.stu_id==sid:
                self.stu_list.remove(i)
                print("")
                break
        else:
            print(f"当前{sid}对应学生不存在")
    def show_stu(self):
        if self.stu_list:
            for i in self.stu_list:
                stu=i.name
                print(stu)
        else:
            print("列表中还没有学生")
    def find_stu(self, sid):
        for stu in self.stu_list:
            if stu.stu_id == sid:
                return stu
        return None
    def set_score(self):
        sid=input("请输入学号")
        for i in self.stu_list:
            if i.stu_id==sid:
                score_str=input("请输入成绩  格式：（学科-分数，学科-分数...）")
                score_list=score_str.replace(",","，").split("，")
                for item in score_list:
                    subject,score=item.split("-")
                    subject=subject.strip()
                    score=float(score.strip())
                    i.add_scores(subject,score)
                print("输入成功")
                break
        else:
            print("学号有误！")

    def show_one_stu(self):
        sid = input("请输入学号")
        stu = self.find_stu(sid)
        if stu:
            print(stu)
        else:
            print(f"当前{sid}对应学生不存在")
    def show_avg(self):
        sid=input("请输入学号")
        stu=self.find_stu(sid)
        if not stu:
            print("学号有误")
            return
        else:
            print(f"{stu.name}的平均成绩为{stu.score_avg():.2f}")



    def manager(self):
        while True:
            print("""*******学生管理*******
            1.添加学生
            2.删除学生
            3.查看所有学生
            4.查看单个学生所有信息
            5.录入成绩
            6.查看学生各科成绩平均数
            7.退出
            """)
            a2=int(input('请输入序号:'))
            if a2==7:
                print("再见！")
                break
            elif a2==1:
                self.add_stu()
            elif a2 == 2:
                self.del_stu()
            elif a2 == 3:
                self.show_stu()
            elif a2 == 4:
                self.show_one_stu()
            elif a2 == 5:
                self.set_score()
            elif a2 == 6:
                self.show_avg()
            else:
                print("输入错误")
Manager().manager()







