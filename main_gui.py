import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

class StudentSystemApp:
    def __init__(self, root):
        self.root = root
        self.root.title("全面版学生成绩管理系统")
        self.root.geometry("850x600") # 稍微拉高一点点窗口适应新控件
        
        # 创建多标签页 (Notebook)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 初始化各个标签页
        self.init_major_tab()
        self.init_class_tab()
        self.init_teacher_tab()
        self.init_course_tab()
        self.init_student_tab()
        self.init_grade_tab()
        
    def get_conn(self):
        conn = sqlite3.connect('school.db')
        conn.execute('PRAGMA foreign_keys = ON;')
        return conn

    # ================= 1. 专业管理 =================
    def init_major_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="专业管理")
        frame_top = tk.Frame(tab, pady=10)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="专业编号:").pack(side=tk.LEFT, padx=5)
        entry_id = tk.Entry(frame_top, width=15)
        entry_id.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="专业名称:").pack(side=tk.LEFT, padx=5)
        entry_name = tk.Entry(frame_top, width=15)
        entry_name.pack(side=tk.LEFT, padx=5)
        tree = ttk.Treeview(tab, columns=("ID", "Name"), show="headings")
        tree.heading("ID", text="专业编号")
        tree.heading("Name", text="专业名称")
        tree.pack(fill=tk.BOTH, expand=True, pady=10)

        def load_data():
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            for row in conn.execute("SELECT * FROM Major"): tree.insert('', 'end', values=row)
            conn.close()

        def add_data():
            conn = self.get_conn()
            try:
                conn.execute("INSERT INTO Major VALUES (?, ?)", (entry_id.get(), entry_name.get()))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", str(e))
            finally: conn.close()
            
        tk.Button(frame_top, text="添加专业", command=add_data).pack(side=tk.LEFT, padx=20)
        load_data()

    # ================= 2. 班级管理 =================
    def init_class_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="班级管理")
        frame_top = tk.Frame(tab, pady=10)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="班级编号:").pack(side=tk.LEFT)
        entry_id = tk.Entry(frame_top, width=10)
        entry_id.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="班级名称:").pack(side=tk.LEFT)
        entry_name = tk.Entry(frame_top, width=10)
        entry_name.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="所属专业编号:").pack(side=tk.LEFT)
        entry_major = tk.Entry(frame_top, width=10)
        entry_major.pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(tab, columns=("ID", "Name", "Major"), show="headings")
        tree.heading("ID", text="班级编号")
        tree.heading("Name", text="班级名称")
        tree.heading("Major", text="所属专业编号")
        tree.pack(fill=tk.BOTH, expand=True)

        def load_data():
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            for row in conn.execute("SELECT * FROM Class"): tree.insert('', 'end', values=row)
            conn.close()

        def add_data():
            conn = self.get_conn()
            try:
                conn.execute("INSERT INTO Class VALUES (?, ?, ?)", (entry_id.get(), entry_name.get(), entry_major.get()))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", "添加失败，请检查所属专业是否存在")
            finally: conn.close()
            
        tk.Button(frame_top, text="添加班级", command=add_data).pack(side=tk.LEFT, padx=10)
        load_data()

    # ================= 3. 教师管理 =================
    def init_teacher_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="教师管理")
        frame_top = tk.Frame(tab, pady=10)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="教师编号:").pack(side=tk.LEFT, padx=5)
        entry_id = tk.Entry(frame_top, width=15)
        entry_id.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="教师姓名:").pack(side=tk.LEFT, padx=5)
        entry_name = tk.Entry(frame_top, width=15)
        entry_name.pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(tab, columns=("ID", "Name"), show="headings")
        tree.heading("ID", text="教师编号")
        tree.heading("Name", text="教师姓名")
        tree.pack(fill=tk.BOTH, expand=True, pady=10)

        def load_data():
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            for row in conn.execute("SELECT * FROM Teacher"): tree.insert('', 'end', values=row)
            conn.close()

        def add_data():
            conn = self.get_conn()
            try:
                conn.execute("INSERT INTO Teacher VALUES (?, ?)", (entry_id.get(), entry_name.get()))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", str(e))
            finally: conn.close()

        tk.Button(frame_top, text="添加教师", command=add_data).pack(side=tk.LEFT, padx=20)
        load_data()

    # ================= 4. 课程管理 =================
    def init_course_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="课程管理")
        frame_top = tk.Frame(tab, pady=10)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="课程编号:").pack(side=tk.LEFT)
        entry_id = tk.Entry(frame_top, width=10)
        entry_id.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="课程名称:").pack(side=tk.LEFT)
        entry_name = tk.Entry(frame_top, width=10)
        entry_name.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="授课教师编号:").pack(side=tk.LEFT)
        entry_tid = tk.Entry(frame_top, width=10)
        entry_tid.pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(tab, columns=("ID", "Name", "TID"), show="headings")
        tree.heading("ID", text="课程编号")
        tree.heading("Name", text="课程名称")
        tree.heading("TID", text="授课教师编号")
        tree.pack(fill=tk.BOTH, expand=True)

        def load_data():
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            for row in conn.execute("SELECT * FROM Course"): tree.insert('', 'end', values=row)
            conn.close()

        def add_data():
            conn = self.get_conn()
            try:
                conn.execute("INSERT INTO Course VALUES (?, ?, ?)", (entry_id.get(), entry_name.get(), entry_tid.get()))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", "添加失败，请检查教师编号是否存在")
            finally: conn.close()

        tk.Button(frame_top, text="添加课程", command=add_data).pack(side=tk.LEFT, padx=10)
        load_data()

    # ================= 5. 学生管理 =================
    def init_student_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="学生管理")
        frame_top = tk.Frame(tab, pady=10)
        frame_top.pack(fill=tk.X)
        
        tk.Label(frame_top, text="学号:").pack(side=tk.LEFT)
        entry_id = tk.Entry(frame_top, width=10)
        entry_id.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="姓名:").pack(side=tk.LEFT)
        entry_name = tk.Entry(frame_top, width=10)
        entry_name.pack(side=tk.LEFT, padx=5)
        tk.Label(frame_top, text="班级编号:").pack(side=tk.LEFT)
        entry_cid = tk.Entry(frame_top, width=10)
        entry_cid.pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(tab, columns=("ID", "Name", "CID"), show="headings")
        tree.heading("ID", text="学号")
        tree.heading("Name", text="姓名")
        tree.heading("CID", text="班级编号")
        tree.pack(fill=tk.BOTH, expand=True)

        def load_data():
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            for row in conn.execute("SELECT * FROM Student"): tree.insert('', 'end', values=row)
            conn.close()

        def add_data():
            conn = self.get_conn()
            try:
                conn.execute("INSERT INTO Student VALUES (?, ?, ?)", (entry_id.get(), entry_name.get(), entry_cid.get()))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", "添加失败，检查班级是否存在")
            finally: conn.close()
            
        def delete_student():
            stu_id = entry_del.get().strip()
            if not messagebox.askyesno("确认", f"确定删除学号 {stu_id} 及其所有成绩吗？"): return
            conn = self.get_conn()
            conn.execute("DELETE FROM Student WHERE StudentID = ?", (stu_id,))
            conn.commit()
            conn.close()
            messagebox.showinfo("成功", "学生及关联成绩已级联删除！")
            load_data()
            
        tk.Button(frame_top, text="添加学生", command=add_data, bg="lightblue").pack(side=tk.LEFT, padx=10)
        tk.Label(frame_top, text="  |  要删除的学号:").pack(side=tk.LEFT)
        entry_del = tk.Entry(frame_top, width=10)
        entry_del.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="删除学生(级联)", command=delete_student, bg="salmon").pack(side=tk.LEFT)
        
        load_data()

    # ================= 6. 成绩管理与查询 (加入特定课程升降序) =================
    def init_grade_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="成绩管理与查询")
        
        # --- 第一行面板：录入与搜索 ---
        frame_top = tk.Frame(tab, pady=5)
        frame_top.pack(fill=tk.X)
        
        tk.Label(frame_top, text="学号:").pack(side=tk.LEFT)
        entry_sid = tk.Entry(frame_top, width=8)
        entry_sid.pack(side=tk.LEFT, padx=2)
        tk.Label(frame_top, text="课程号:").pack(side=tk.LEFT)
        entry_cid = tk.Entry(frame_top, width=8)
        entry_cid.pack(side=tk.LEFT, padx=2)
        tk.Label(frame_top, text="分数:").pack(side=tk.LEFT)
        entry_score = tk.Entry(frame_top, width=6)
        entry_score.pack(side=tk.LEFT, padx=2)
        tk.Button(frame_top, text="录入成绩", command=lambda: add_grade(), bg="plum").pack(side=tk.LEFT, padx=10)
        
        tk.Label(frame_top, text=" | 网上查询(按学号):").pack(side=tk.LEFT, padx=5)
        entry_search = tk.Entry(frame_top, width=10)
        entry_search.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="🔍 查询", command=lambda: search_online(), bg="lightyellow").pack(side=tk.LEFT)

        # --- 第二行面板：特定课程的升降序筛选 (满足你的最新要求) ---
        frame_sort = tk.Frame(tab, pady=5)
        frame_sort.pack(fill=tk.X)
        
        tk.Label(frame_sort, text="筛选课程(填课程名或课程号):").pack(side=tk.LEFT, padx=5)
        entry_sort_course = tk.Entry(frame_sort, width=15)
        entry_sort_course.pack(side=tk.LEFT, padx=5)
        
        tk.Label(frame_sort, text="排序规则:").pack(side=tk.LEFT, padx=5)
        # 使用下拉菜单选择升降序
        combo_sort = ttk.Combobox(frame_sort, values=["降序 (高分到低分)", "升序 (低分到高分)"], state="readonly", width=18)
        combo_sort.current(0) # 默认选中降序
        combo_sort.pack(side=tk.LEFT, padx=5)
        
        # --- 数据表格 ---
        tree = ttk.Treeview(tab, columns=("SID", "SName", "CName", "Score"), show="headings")
        tree.heading("SID", text="学号")
        tree.heading("SName", text="姓名")
        tree.heading("CName", text="课程名称")
        tree.heading("Score", text="成绩分数")
        tree.pack(fill=tk.BOTH, expand=True, pady=10)

        # --- 核心功能函数 ---
        def load_data(sql_query=None, params=()):
            for row in tree.get_children(): tree.delete(row)
            conn = self.get_conn()
            if sql_query is None:
                sql_query = '''SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
                               FROM Grade 
                               JOIN Student ON Grade.StudentID = Student.StudentID 
                               JOIN Course ON Grade.CourseID = Course.CourseID'''
            for row in conn.execute(sql_query, params):
                tree.insert('', 'end', values=row)
            conn.close()

        def add_grade():
            conn = self.get_conn()
            try:
                score = float(entry_score.get())
                conn.execute("INSERT INTO Grade (StudentID, CourseID, Score) VALUES (?, ?, ?)", 
                             (entry_sid.get(), entry_cid.get(), score))
                conn.commit()
                load_data()
            except Exception as e: messagebox.showerror("错误", "录入失败，检查信息是否正确，分数必须是数字。")
            finally: conn.close()

        def search_online():
            search_id = entry_search.get().strip()
            if not search_id:
                load_data()
            else:
                sql = '''SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
                         FROM Grade 
                         JOIN Student ON Grade.StudentID = Student.StudentID 
                         JOIN Course ON Grade.CourseID = Course.CourseID
                         WHERE Student.StudentID = ?'''
                load_data(sql, (search_id,))

        def sort_specific_course():
            """核心：筛选特定课程并自定义升降序"""
            course_keyword = entry_sort_course.get().strip()
            
            if not course_keyword:
                messagebox.showwarning("提示", "请输入要排序的课程名称或课程号！\n例如：Python程序设计 或 K01")
                return
                
            # 判断用户选择的是升序还是降序
            sort_order_text = combo_sort.get()
            if "降序" in sort_order_text:
                order_sql = "DESC"
            else:
                order_sql = "ASC"
                
            # 执行带条件筛选和排序的SQL
            sql = f'''
                SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
                FROM Grade 
                JOIN Student ON Grade.StudentID = Student.StudentID 
                JOIN Course ON Grade.CourseID = Course.CourseID
                WHERE Course.CourseID = ? OR Course.CourseName = ?
                ORDER BY Grade.Score {order_sql}
            '''
            # 传入两次 course_keyword，一次匹配ID，一次匹配名称
            load_data(sql, (course_keyword, course_keyword))

        tk.Button(frame_sort, text="🚀 执行筛选并排序", command=sort_specific_course, bg="lightgreen").pack(side=tk.LEFT, padx=10)
        tk.Button(frame_sort, text="重置显示全部", command=lambda: load_data(), bg="lightblue").pack(side=tk.LEFT, padx=5)

        load_data()

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentSystemApp(root)
    root.mainloop()