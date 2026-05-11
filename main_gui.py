import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# --- 数据库操作辅助函数 ---
def get_db_connection():
    # 连接数据库，并务必开启外键支持（这样删除学生时才会连带删除成绩）
    conn = sqlite3.connect('school.db')
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn

# --- 核心功能函数 ---
def query_all():
    """查询所有学生的成绩信息"""
    for row in tree.get_children():
        tree.delete(row) # 清空表格旧数据
        
    conn = get_db_connection()
    cursor = conn.cursor()
    # 联合查询：把学生、课程、成绩拼在一起看
    cursor.execute('''
        SELECT Student.StudentID, Student.StudentName, Course.CourseName, Grade.Score 
        FROM Student
        LEFT JOIN Grade ON Student.StudentID = Grade.StudentID
        LEFT JOIN Course ON Grade.CourseID = Course.CourseID
    ''')
    for row in cursor.fetchall():
        tree.insert('', 'end', values=row)
    conn.close()

def sort_by_score():
    """按某门课程的成绩降序排列（满足任务书：成绩排序要求）"""
    for row in tree.get_children():
        tree.delete(row)
        
    conn = get_db_connection()
    cursor = conn.cursor()
    # 这里我们固定按 'Python程序设计' 这门课降序排列（DESC），你也可以扩展成输入框输入课程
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
    """删除某位学生（验证任务书：连带删除成绩信息）"""
    stu_id = entry_delete.get().strip()
    if not stu_id:
        messagebox.showwarning("警告", "请输入要删除的学号！")
        return
        
    # 弹窗二次确认
    if not messagebox.askyesno("确认", f"确定要删除学号为 {stu_id} 的学生吗？\n警告：相关的成绩也会被一并删除！"):
        return

    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 检查该学生是否存在
    cursor.execute("SELECT * FROM Student WHERE StudentID = ?", (stu_id,))
    if not cursor.fetchone():
         messagebox.showerror("错误", "该学号不存在！")
         conn.close()
         return

    # 执行删除学生！由于我们在建表时加了 ON DELETE CASCADE，成绩表里的记录会自动消失！
    cursor.execute("DELETE FROM Student WHERE StudentID = ?", (stu_id,))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("成功", f"成功删除学生 {stu_id} 及其所有成绩记录！")
    query_all() # 刷新表格

# --- 界面设计 ---
root = tk.Tk()
root.title("学生成绩管理系统 (简易版)")
root.geometry("600x400")

# --- 顶部控制面板 ---
frame_top = tk.Frame(root, pady=10)
frame_top.pack(fill=tk.X)

btn_query = tk.Button(frame_top, text="刷新/查询所有成绩", command=query_all, bg="lightblue")
btn_query.pack(side=tk.LEFT, padx=10)

btn_sort = tk.Button(frame_top, text="按Python成绩降序排列", command=sort_by_score, bg="lightgreen")
btn_sort.pack(side=tk.LEFT, padx=10)

tk.Label(frame_top, text="学号:").pack(side=tk.LEFT, padx=(20, 0))
entry_delete = tk.Entry(frame_top, width=10)
entry_delete.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(frame_top, text="删除学生", command=delete_student, bg="salmon")
btn_delete.pack(side=tk.LEFT, padx=5)

# --- 中间数据表格 (Treeview) ---
columns = ("StudentID", "StudentName", "CourseName", "Score")
tree = ttk.Treeview(root, columns=columns, show="headings")

# 设置表头
tree.heading("StudentID", text="学号")
tree.heading("StudentName", text="姓名")
tree.heading("CourseName", text="课程名称")
tree.heading("Score", text="成绩")

# 设置列宽
tree.column("StudentID", width=100, anchor=tk.CENTER)
tree.column("StudentName", width=100, anchor=tk.CENTER)
tree.column("CourseName", width=200, anchor=tk.CENTER)
tree.column("Score", width=100, anchor=tk.CENTER)

tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# 程序启动时自动查询一次数据
query_all()

# 运行主循环
root.mainloop()