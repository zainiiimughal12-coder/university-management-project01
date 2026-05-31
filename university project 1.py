import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ================= DATABASE =================
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="abc123def",
    database="university_db"
)
cursor = conn.cursor()

# ================= LOGIN WINDOW =================
login = tk.Tk()
login.title("Admin Login")
login.geometry("400x250")

USERNAME = "admin"
PASSWORD = "1234"

u = tk.StringVar()
p = tk.StringVar()

tk.Label(login, text="Username").pack(pady=10)
tk.Entry(login, textvariable=u).pack()

tk.Label(login, text="Password").pack(pady=10)
tk.Entry(login, textvariable=p, show="*").pack()


def check_login():
    if u.get() == USERNAME and p.get() == PASSWORD:
        login.destroy()
        open_main_app()
    else:
        messagebox.showerror("Error", "Invalid Username or Password")


tk.Button(login, text="Login", bg="green", fg="white",
          command=check_login).pack(pady=20)


# ================= MAIN APP =================
def open_main_app():

    root = tk.Tk()
    root.title("University Management System")
    root.geometry("1550x900")
    root.configure(bg="lightblue")

    nb = ttk.Notebook(root)
    nb.pack(fill="both", expand=True)

    # ================= STUDENTS =================
    st = tk.Frame(nb, bg="lightblue")
    nb.add(st, text="Students")

    s_roll = tk.StringVar()
    s_name = tk.StringVar()
    s_email = tk.StringVar()
    s_prog = tk.StringVar()
    s_search = tk.StringVar()

    tk.Label(st, text="Roll No").grid(row=0, column=0)
    tk.Entry(st, textvariable=s_roll).grid(row=0, column=1)

    tk.Label(st, text="Name").grid(row=1, column=0)
    tk.Entry(st, textvariable=s_name).grid(row=1, column=1)

    tk.Label(st, text="Email").grid(row=2, column=0)
    tk.Entry(st, textvariable=s_email).grid(row=2, column=1)

    tk.Label(st, text="Program").grid(row=3, column=0)
    tk.Entry(st, textvariable=s_prog).grid(row=3, column=1)

    def fetch_students():
        st_table.delete(*st_table.get_children())
        cursor.execute("SELECT * FROM students")
        for r in cursor.fetchall():
            st_table.insert("", tk.END, values=r)

    def add_student():
        cursor.execute("""
            INSERT INTO students(roll_no,student_name,student_email,student_program)
            VALUES(%s,%s,%s,%s)
        """, (s_roll.get(), s_name.get(), s_email.get(), s_prog.get()))
        conn.commit()
        fetch_students()

    def delete_student():
        sel = st_table.focus()
        if sel:
            data = st_table.item(sel)
            cursor.execute("DELETE FROM students WHERE roll_no=%s",
                           (data['values'][0],))
            conn.commit()
            fetch_students()

    def search_student():
        q = s_search.get()
        st_table.delete(*st_table.get_children())
        cursor.execute("""
            SELECT * FROM students
            WHERE roll_no LIKE %s OR student_name LIKE %s
        """, (f"%{q}%", f"%{q}%"))
        for r in cursor.fetchall():
            st_table.insert("", tk.END, values=r)

    tk.Button(st, text="Add", command=add_student).grid(row=4, column=0)
    tk.Button(st, text="Delete", command=delete_student).grid(row=4, column=1)
    tk.Button(st, text="View", command=fetch_students).grid(row=4, column=2)

    tk.Entry(st, textvariable=s_search).grid(row=5, column=0)
    tk.Button(st, text="Search", command=search_student).grid(row=5, column=1)

    st_table = ttk.Treeview(st, columns=("Roll", "Name", "Email", "Program"), show="headings")
    for c in ("Roll", "Name", "Email", "Program"):
        st_table.heading(c, text=c)
        st_table.column(c, width=150)
    st_table.grid(row=6, column=0, columnspan=4)

    fetch_students()

    # ================= TEACHERS =================
    t = tk.Frame(nb, bg="lightyellow")
    nb.add(t, text="Teachers")

    t_name = tk.StringVar()
    t_email = tk.StringVar()
    t_qual = tk.StringVar()
    t_search = tk.StringVar()

    tk.Label(t, text="Name").grid(row=0, column=0)
    tk.Entry(t, textvariable=t_name).grid(row=0, column=1)

    tk.Label(t, text="Email").grid(row=1, column=0)
    tk.Entry(t, textvariable=t_email).grid(row=1, column=1)

    tk.Label(t, text="Qualification").grid(row=2, column=0)
    tk.Entry(t, textvariable=t_qual).grid(row=2, column=1)

    def fetch_teachers():
        t_table.delete(*t_table.get_children())
        cursor.execute("SELECT * FROM teachers")
        for r in cursor.fetchall():
            t_table.insert("", tk.END, values=r)

    def add_teacher():
        cursor.execute("""
            INSERT INTO teachers(name,email,qualification)
            VALUES(%s,%s,%s)
        """, (t_name.get(), t_email.get(), t_qual.get()))
        conn.commit()
        fetch_teachers()

    def delete_teacher():
        sel = t_table.focus()
        if sel:
            data = t_table.item(sel)
            cursor.execute("DELETE FROM teachers WHERE teacher_id=%s",
                           (data['values'][0],))
            conn.commit()
            fetch_teachers()

    def search_teacher():
        q = t_search.get()
        t_table.delete(*t_table.get_children())
        cursor.execute("""
            SELECT * FROM teachers
            WHERE teacher_id LIKE %s OR name LIKE %s OR email LIKE %s OR qualification LIKE %s
        """, (f"%{q}%", f"%{q}%", f"%{q}%", f"%{q}%"))
        for r in cursor.fetchall():
            t_table.insert("", tk.END, values=r)

    tk.Button(t, text="Add", command=add_teacher).grid(row=3, column=0)
    tk.Button(t, text="Delete", command=delete_teacher).grid(row=3, column=1)
    tk.Button(t, text="View", command=fetch_teachers).grid(row=3, column=2)

    tk.Entry(t, textvariable=t_search).grid(row=4, column=0)
    tk.Button(t, text="Search", command=search_teacher).grid(row=4, column=1)

    t_table = ttk.Treeview(t, columns=("ID", "Name", "Email", "Qual"), show="headings")
    for c in ("ID", "Name", "Email", "Qual"):
        t_table.heading(c, text=c)
        t_table.column(c, width=150)
    t_table.grid(row=5, column=0, columnspan=4)

    fetch_teachers()

    # ================= COURSES =================
    c = tk.Frame(nb, bg="lightgreen")
    nb.add(c, text="Courses")

    c_name = tk.StringVar()
    c_credit = tk.StringVar()
    c_tid = tk.StringVar()
    c_search = tk.StringVar()

    tk.Label(c, text="Course Name").grid(row=0, column=0)
    tk.Entry(c, textvariable=c_name).grid(row=0, column=1)

    tk.Label(c, text="Credits").grid(row=1, column=0)
    tk.Entry(c, textvariable=c_credit).grid(row=1, column=1)

    tk.Label(c, text="Teacher ID").grid(row=2, column=0)
    tk.Entry(c, textvariable=c_tid).grid(row=2, column=1)

    def fetch_courses():
        c_table.delete(*c_table.get_children())
        cursor.execute("SELECT * FROM courses")
        for r in cursor.fetchall():
            c_table.insert("", tk.END, values=r)

    def add_course():
        cursor.execute("""
            INSERT INTO courses(course_name,credits,teacher_id)
            VALUES(%s,%s,%s)
        """, (c_name.get(), c_credit.get(), c_tid.get()))
        conn.commit()
        fetch_courses()

    def delete_course():
        sel = c_table.focus()
        if sel:
            data = c_table.item(sel)
            cursor.execute("DELETE FROM courses WHERE course_id=%s",
                           (data['values'][0],))
            conn.commit()
            fetch_courses()

    def search_course():
        q = c_search.get()
        c_table.delete(*c_table.get_children())
        cursor.execute("""
            SELECT * FROM courses
            WHERE course_id LIKE %s OR course_name LIKE %s OR credits LIKE %s OR teacher_id LIKE %s
        """, (f"%{q}%", f"%{q}%", f"%{q}%", f"%{q}%"))
        for r in cursor.fetchall():
            c_table.insert("", tk.END, values=r)

    tk.Button(c, text="Add", command=add_course).grid(row=3, column=0)
    tk.Button(c, text="Delete", command=delete_course).grid(row=3, column=1)
    tk.Button(c, text="View", command=fetch_courses).grid(row=3, column=2)

    tk.Entry(c, textvariable=c_search).grid(row=4, column=0)
    tk.Button(c, text="Search", command=search_course).grid(row=4, column=1)

    c_table = ttk.Treeview(c, columns=("ID", "Course", "Credits", "Teacher"), show="headings")
    for ccol in ("ID", "Course", "Credits", "Teacher"):
        c_table.heading(ccol, text=ccol)
        c_table.column(ccol, width=150)
    c_table.grid(row=5, column=0, columnspan=4)

    fetch_courses()

    # ================= ENROLLMENT (SEARCH ADDED) =================
    e = tk.Frame(nb, bg="pink")
    nb.add(e, text="Enrollment")

    e_sid = tk.StringVar()
    e_cid = tk.StringVar()
    e_sem = tk.StringVar()
    e_search = tk.StringVar()

    tk.Label(e, text="Student ID").grid(row=0, column=0)
    tk.Entry(e, textvariable=e_sid).grid(row=0, column=1)

    tk.Label(e, text="Course ID").grid(row=1, column=0)
    tk.Entry(e, textvariable=e_cid).grid(row=1, column=1)

    tk.Label(e, text="Semester").grid(row=2, column=0)
    tk.Entry(e, textvariable=e_sem).grid(row=2, column=1)

    def fetch_enroll():
        e_table.delete(*e_table.get_children())
        cursor.execute("SELECT * FROM enrollments")
        for r in cursor.fetchall():
            e_table.insert("", tk.END, values=r)

    def add_enroll():
        cursor.execute("""
            INSERT INTO enrollments(student_id,course_id,semester)
            VALUES(%s,%s,%s)
        """, (e_sid.get(), e_cid.get(), e_sem.get()))
        conn.commit()
        fetch_enroll()

    def delete_enroll():
        sel = e_table.focus()
        if sel:
            data = e_table.item(sel)
            cursor.execute("DELETE FROM enrollments WHERE enrollment_id=%s",
                           (data['values'][0],))
            conn.commit()
            fetch_enroll()

    def search_enroll():
        q = e_search.get()
        e_table.delete(*e_table.get_children())
        cursor.execute("""
            SELECT * FROM enrollments
            WHERE enrollment_id LIKE %s OR student_id LIKE %s OR course_id LIKE %s OR semester LIKE %s
        """, (f"%{q}%", f"%{q}%", f"%{q}%", f"%{q}%"))
        for r in cursor.fetchall():
            e_table.insert("", tk.END, values=r)

    tk.Button(e, text="Add", command=add_enroll).grid(row=3, column=0)
    tk.Button(e, text="Delete", command=delete_enroll).grid(row=3, column=1)
    tk.Button(e, text="View", command=fetch_enroll).grid(row=3, column=2)

    tk.Entry(e, textvariable=e_search).grid(row=4, column=0)
    tk.Button(e, text="Search", command=search_enroll).grid(row=4, column=1)

    e_table = ttk.Treeview(e, columns=("ID", "Student", "Course", "Semester"), show="headings")
    for c in ("ID", "Student", "Course", "Semester"):
        e_table.heading(c, text=c)
        e_table.column(c, width=150)
    e_table.grid(row=5, column=0, columnspan=4)

    fetch_enroll()

    root.mainloop()


login.mainloop()
