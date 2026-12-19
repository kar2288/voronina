from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

from db.db_select import (users_select_all, user_select_one, ball_select,
                          type_select_all, method_select_all, method_info_select)
from db.db_update import update_user_info, update_method
from db.db_delete import delete_ball
from db.db_insert import predmet_insert, ball_insert

columns = {"возраст": "age", "телефон": "phone", "рост": "height"}


def startwin(role):
    main_root = Tk()
    main_root.title("Воронина")
    main_root.geometry("600x480")
    main_root['bg'] = '#CFCFCF'
    main_root.iconphoto(False, PhotoImage(file="img/icon.png"))

    # меню

    def exit_app():
        main_root.destroy()

    def o_prog():
        messagebox.showinfo("О программе", "Разработано для просмотра оценок")

    def rukovodstvo():
        messagebox.showinfo("Руководство пользователя",
                            "Выберите студента и поле, затем нажмите -Обновить- чтобы сохранить изменения.\n"
                            "Оценки вводятся так: предмет: 4, 5, 3 (каждый предмет с новой строки).\n"
                            "Менять данные может только администратор")

    def open_file_dialog():
        try:
            if notebook.index("current") == 0:
                text_frame = text1
            else:
                text_frame = text2

            filepath = filedialog.askopenfilename()
            if filepath != "":
                with open(filepath, "r", encoding="utf-8") as file:
                    text = file.read()
                text_frame.delete("1.0", END)
                text_frame.insert("1.0", text)
        except Exception:
            messagebox.showerror("Ошибка", "Не удалось открыть файл")

    def save_file_dialog():
        try:
            if notebook.index("current") == 0:
                text_frame = text1
            else:
                text_frame = text2

            filepath = filedialog.asksaveasfilename()
            if filepath != "":
                text = text_frame.get("1.0", END)
                with open(filepath, "w", encoding="utf-8") as file:
                    file.write(text)
        except Exception:
            messagebox.showerror("Ошибка", "Не удалось сохранить файл")


    main_root.option_add("*tearOff", FALSE)

    main_menu = Menu(main_root)

    file_menu = Menu(main_menu)
    file_menu.add_command(label="Открыть", command=open_file_dialog)
    file_menu.add_command(label="Сохранить", command=save_file_dialog)
    file_menu.add_command(label="Выход", command=exit_app)

    help_menu = Menu(main_menu)
    help_menu.add_command(label="О программе", command=o_prog)
    help_menu.add_command(label="Руководство пользователя", command=rukovodstvo)

    main_menu.add_cascade(label="Файл", menu=file_menu)
    main_menu.add_cascade(label="Справка", menu=help_menu)

    main_root.config(menu=main_menu)

    notebook = ttk.Notebook(main_root)
    notebook.pack(expand=True, fill=BOTH, padx=5, pady=5)

    # первая вкладка
    frame1 = Frame(notebook, bg='#CFCFCF')
    frame1.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame1, text="Оценки")

    def view_field():
        name = students.get()
        field = selection.get()
        if not (name and field):
            return
        text1.delete("1.0", END)
        if field == "оценки":
            d = {}
            for row in ball_select(name):
                d.setdefault(row["name"], []).append(row["result"])
            text = "\n".join(f"{k}: {v}" for k, v in d.items())
        else:
            text = str(user_select_one(name)[columns[field]])
        text1.insert("1.0", text)

    def selected_student(event):
        selection['values'] = list(columns.keys()) + ["оценки"]
        selection.set('')
        text1.delete("1.0", END)

    def selected_selection(event):
        view_field()

    students = ttk.Combobox(frame1, values=[i["fio"] for i in users_select_all()], state="readonly", width=30)
    students.pack(pady=10)
    students.bind("<<ComboboxSelected>>", selected_student)

    selection = ttk.Combobox(frame1, state="readonly", width=30)
    selection.pack(pady=10)
    selection.bind("<<ComboboxSelected>>", selected_selection)

    text1 = Text(frame1, width=50, height=10, bg='white')
    text1.pack(pady=5, padx=10, fill=BOTH, expand=True)

    # вторая вкладка
    frame2 = Frame(notebook, bg='#CFCFCF')
    frame2.pack(fill=BOTH, expand=TRUE)
    notebook.add(frame2, text="Методы")

    def selected_type(event):
        dtype = types_combo.get()
        methods_combo['values'] = [i["name_methods"] for i in method_select_all(dtype)]
        methods_combo.set('')
        text2.delete("1.0", END)

    def selected_method(event):
        dtype = types_combo.get()
        method = methods_combo.get()
        if dtype and method:
            text2.delete("1.0", END)
            text2.insert("1.0", method_info_select(dtype, method))

    types_combo = ttk.Combobox(frame2, values=[i["name"] for i in type_select_all()], state="readonly", width=30)
    types_combo.pack(pady=10)
    types_combo.bind("<<ComboboxSelected>>", selected_type)

    methods_combo = ttk.Combobox(frame2, state="readonly", width=30)
    methods_combo.pack(pady=10)
    methods_combo.bind("<<ComboboxSelected>>", selected_method)

    text2 = Text(frame2, width=50, height=10, bg='white')
    text2.pack(pady=5, padx=10, fill=BOTH, expand=True)

    # обновление
    def update():
        if role != "admin":
            messagebox.showwarning("Нет доступа", "Изменять данные может только администратор")
            return

        name = students.get()
        field = selection.get()
        if name and field:
            text = text1.get("1.0", END).strip()
            if field == "оценки":
                d = {}
                for line in text.splitlines():
                    if line.strip() == "":
                        continue
                    if ":" not in line:
                        messagebox.showerror("Ошибка", f"В строке -{line}- нет двоеточия")
                        return
                    k, v = line.split(":", 1)
                    marks = [int(i) for i in v if i.isdigit()]
                    if k.strip() == "" or not marks or any(m < 2 or m > 5 for m in marks):
                        messagebox.showerror("Ошибка", f"Проверьте строку -{line}- (оценки от 2 до 5)")
                        return
                    d[k.strip()] = marks
                if not d:
                    messagebox.showerror("Ошибка", "Список оценок пуст")
                    return
                delete_ball(name)
                for k, v in d.items():
                    predmet_insert(k)
                    for b in v:
                        ball_insert(b, k, name)
            else:
                if field in ("возраст", "рост") and not text.isdigit():
                    messagebox.showerror("Ошибка", f"Поле -{field}- должно быть числом")
                    return
                update_user_info(columns[field], text, name)
            view_field()

        dtype = types_combo.get()
        method = methods_combo.get()
        if dtype and method:
            update_method(text2.get("1.0", END).strip(), dtype, method)

        messagebox.showinfo("Готово", "Данные обновлены")

    button_update = Button(main_root, text="Обновить", bg='red', fg="white", width=40, command=update)
    button_update.pack(pady=10)

    return main_root


if __name__ == "__main__":
    startwin("admin").mainloop()
