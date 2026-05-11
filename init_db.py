import sqlite3

def create_database():
    # 1. 连接到SQLite数据库（如果不存在，会自动生成一个叫 school.db 的文件）
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()

    # 重点：SQLite默认关闭外键约束，必须手动开启，级联删除才会生效！
    cursor.execute('PRAGMA foreign_keys = ON;')

    # 2. 创建专业表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Major (
            MajorID TEXT PRIMARY KEY,
            MajorName TEXT NOT NULL
        )
    ''')

    # 3. 创建班级表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Class (
            ClassID TEXT PRIMARY KEY,
            ClassName TEXT NOT NULL,
            MajorID TEXT,
            FOREIGN KEY (MajorID) REFERENCES Major(MajorID)
        )
    ''')

    # 4. 创建学生表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Student (
            StudentID TEXT PRIMARY KEY,
            StudentName TEXT NOT NULL,
            ClassID TEXT,
            FOREIGN KEY (ClassID) REFERENCES Class(ClassID)
        )
    ''')

    # 5. 创建教师表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Teacher (
            TeacherID TEXT PRIMARY KEY,
            TeacherName TEXT NOT NULL
        )
    ''')

    # 6. 创建课程表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Course (
            CourseID TEXT PRIMARY KEY,
            CourseName TEXT NOT NULL,
            TeacherID TEXT,
            FOREIGN KEY (TeacherID) REFERENCES Teacher(TeacherID)
        )
    ''')

    # 7. 创建成绩表 (核心考点：ON DELETE CASCADE 实现了连带删除)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Grade (
            GradeID INTEGER PRIMARY KEY AUTOINCREMENT,
            StudentID TEXT,
            CourseID TEXT,
            Score REAL,
            FOREIGN KEY (StudentID) REFERENCES Student(StudentID) ON DELETE CASCADE,
            FOREIGN KEY (CourseID) REFERENCES Course(CourseID) ON DELETE CASCADE
        )
    ''')

    # 8. 插入一些测试数据（方便我们后面做界面时有数据可以查）
    try:
        cursor.execute("INSERT INTO Major VALUES ('M01', '软件工程')")
        cursor.execute("INSERT INTO Class VALUES ('C01', '软件1班', 'M01')")
        cursor.execute("INSERT INTO Student VALUES ('S001', '张三', 'C01')")
        cursor.execute("INSERT INTO Student VALUES ('S002', '李四', 'C01')")
        cursor.execute("INSERT INTO Teacher VALUES ('T01', '王老师')")
        cursor.execute("INSERT INTO Course VALUES ('K01', 'Python程序设计', 'T01')")
        
        # 张三考了95，李四考了88
        cursor.execute("INSERT INTO Grade (StudentID, CourseID, Score) VALUES ('S001', 'K01', 95)")
        cursor.execute("INSERT INTO Grade (StudentID, CourseID, Score) VALUES ('S002', 'K01', 88)")
        
        print("数据库初始化成功！测试数据已写入。")
    except sqlite3.IntegrityError:
        print("数据库已经存在，无需重复初始化。")

    # 提交并关闭连接
    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_database()