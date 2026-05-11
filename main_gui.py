import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# --- 数据库操作辅助函数 ---
def get_db_connection():
    conn = sqlite3.connect('school.db')
    conn.execute('PRAGMA foreign_keys = ON;') # 务必开启外键
    return conn

# --- 核心功能函数 ---
def query_all():
    """查询所有数据刷新表格"""
    for row in tree.get_children():
        tree.delete(row)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
        FROM Student
        JOIN Grade ON Student.StudentID = Grade.StudentID
        JOIN Course ON Grade.CourseID = Course.CourseID
    ''')
    for row in cursor.fetchall():
        tree.insert('', 'end', values=row)
    conn.close()

def search_student():
    """按学号查询某个学生成绩"""
    search_id = entry_search.get().strip()
    if not search_id:
        query_all() # 如果搜索框为空，就显示全部
        return
        
    for row in tree.get_children():
        tree.delete(row)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
        FROM Student
        JOIN Grade ON Student.StudentID = Grade.StudentID
        JOIN Course ON Grade.CourseID = Course.CourseID
        WHERE Student.StudentID = ?
    ''', (search_id,))
    
    results = cursor.fetchall()
    if not results:
        messagebox.showinfo("提示", "未查询到该学号的成绩信息！")
    else:
        for row in results:
            tree.insert('', 'end', values=row)
    conn.close()

def sort_by_score():
    """按成绩降序排列"""
    for row in tree.get_children():
        tree.delete(row)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
        FROM Student
        JOIN Grade ON Student.StudentID = Grade.StudentID
        JOIN Course ON Grade.CourseID = Course.CourseID
        WHERE Course.CourseName = 'Python程序设计'
        ORDER BY Grade.Score DESC
    ''')
    for row in cursor.fetchall():
        tree.insert('', 'end', values=row)
    conn.close()

def delete_student():
    """删除某位学生及连带成绩"""
    stu_id = entry_delete.get().strip()
    if not stu_id:
        messagebox.showwarning("警告", "请输入要删除的学号！")
        return
    if not messagebox.askyesno("确认", f"确定要删除学号为 {stu_id} 的学生及其所有成绩吗？"):
        return

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Student WHERE StudentID = ?", (stu_id,))
    if not cursor.fetchone():
         messagebox.showerror("错误", "该学号不存在！")
         conn.close()
         return

    cursor.execute("DELETE FROM Student WHERE StudentID = ?", (stu_id,))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("成功", "删除成功！")
    entry_delete.delete(0, tk.END) # 清空输入框
    query_all() 

def add_record():
    """录入新学生和成绩"""
    stu_id = entry_add_id.get().strip()
    stu_name = entry_add_name.get().strip()
    score_str = entry_add_score.get().strip()

    # 1. 检查是否漏填
    if not stu_id or not stu_name or not score_str:
        messagebox.showwarning("警告", "请填写完整信息！")
        return

    # 2. 检查成绩是不是填了字母（防崩溃机制）
    try:
        score = float(score_str)
    except ValueError:
        messagebox.showerror("错误", "成绩必须是数字！")
        return

    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # 先看看这学生是不是已经在库里了，如果不在就新建
        cursor.execute("SELECT * FROM Student WHERE StudentID=?", (stu_id,))
        if not cursor.fetchone():
            # 默认分入 C01 班级
            cursor.execute("INSERT INTO Student (StudentID, StudentName, ClassID) VALUES (?, ?, 'C01')", (stu_id, stu_name))
        
        # 写入成绩（默认 Python 课程，CourseID 为 K01）
        cursor.execute("INSERT INTO Grade (StudentID, CourseID, Score) VALUES (?, 'K01', ?)", (stu_id, score))
        
        conn.commit()
        messagebox.showinfo("成功", "成绩录入成功！")
        
        # 清空下面的输入框
        entry_add_id.delete(0, tk.END)
        entry_add_name.delete(0, tk.END)
        entry_add_score.delete(0, tk.END)
        
        query_all() # 刷新表格显示新数据
        
    except Exception as e:
         messagebox.showerror("数据库错误", f"发生错误: {e}")
    finally:
        conn.close()

# --- 界面UI设计 ---
root = tk.Tk()
root.title("学生成绩管理系统 (专业数据库版)")
root.geometry("750x450") # 稍微调大一点窗口

# --- 顶部：搜索与排序面板 ---
frame_top = tk.Frame(root, pady=10)
frame_top.pack(fill=tk.X, padx=10)

btn_query = tk.Button(frame_top, text="显示全部", command=query_all, bg="lightblue", width=10)
btn_query.grid(row=0, column=0, padx=5)

tk.Label(frame_top, text="输入学号:").grid(row=0, column=1, padx=5)
entry_search = tk.Entry(frame_top, width=12)
entry_search.grid(row=0, column=2, padx=5)

btn_search = tk.Button(frame_top, text="🔍 查询", command=search_student, bg="lightyellow")
btn_search.grid(row=0, column=3, padx=5)

btn_sort = tk.Button(frame_top, text="按成绩降序排列", command=sort_by_score, bg="lightgreen")
btn_sort.grid(row=0, column=4, padx=20)

tk.Label(frame_top, text="删除学号:").grid(row=0, column=5, padx=5)
entry_delete = tk.Entry(frame_top, width=10)
entry_delete.grid(row=0, column=6, padx=5)

btn_delete = tk.Button(frame_top, text="🗑️ 级联删除", command=delete_student, bg="salmon")
btn_delete.grid(row=0, column=7, padx=5)


# --- 中间：数据表格面板 ---
columns = ("StudentID", "StudentName", "CourseName", "Score")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)

tree.heading("StudentID", text="学号")
tree.heading("StudentName", text="姓名")
tree.heading("CourseName", text="课程名称")
tree.heading("Score", text="成绩")

tree.column("StudentID", width=120, anchor=tk.CENTER)
tree.column("StudentName", width=120, anchor=tk.CENTER)
tree.column("CourseName", width=250, anchor=tk.CENTER)
tree.column("Score", width=120, anchor=tk.CENTER)

tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)


# --- 底部：录入数据面板 ---
frame_bottom = tk.LabelFrame(root, text="新增学生与成绩", pady=10, padx=10)
frame_bottom.pack(fill=tk.X, padx=15, pady=10)

tk.Label(frame_bottom, text="学号:").grid(row=0, column=0, padx=5)
entry_add_id = tk.Entry(frame_bottom, width=15)
entry_add_id.grid(row=0, column=1, padx=5)

tk.Label(frame_bottom, text="姓名:").grid(row=0, column=2, padx=5)
entry_add_name = tk.Entry(frame_bottom, width=15)
entry_add_name.grid(row=0, column=3, padx=5)

tk.Label(frame_bottom, text="成绩:").grid(row=0, column=4, padx=5)
entry_add_score = tk.Entry(frame_bottom, width=10)
entry_add_score.grid(row=0, column=5, padx=5)

btn_add = tk.Button(frame_bottom, text="➕ 确认录入", command=add_record, bg="plum")
btn_add.grid(row=0, column=6, padx=20)

# 启动程序时刷新一下数据
query_all()
root.mainloop()