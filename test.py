import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, 
    QWidget, 
    QLabel, 
    QLineEdit,
    QPushButton, 
    QListWidget, 
    QVBoxLayout,
    QMessageBox
)



class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("список задач")
        self.resize(400, 400)

        self.connect_db()
        self.init_db()
        self.init_ui()
        self.get_tasks()


    def connect_db(self):
        self.conn = sqlite3.connect("tasks.db")
        self.cursor = self.conn.cursor()


    def init_db(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL
        )
        """)
        self.conn.commit()



    def init_ui(self):
        layout = QVBoxLayout()

        self.label = QLabel("введите задачу")

        self.input_task = QLineEdit()
        self.input_task.setPlaceholderText("например: выучить PyQt6")

        self.add_btn = QPushButton("добавить")
        self.delete_btn = QPushButton("удалить выбраную задачу")

        self.task_list = QListWidget()

        layout.addWidget(self.label)
        layout.addWidget(self.input_task)
        layout.addWidget(self.add_btn)
        layout.addWidget(self.delete_btn)
        layout.addWidget(self.task_list)

        self.setLayout(layout)

        self.add_btn.clicked.connect(self.add_task)
        self.delete_btn.clicked.connect(self.delete_task)


    def add_task(self):
        text = self.input_task.text().strip()

        if not text:
            QMessageBox.warning(self, "ошибка", "введите текст задачи!")
            return

        self.cursor.execute(
            "INSERT INTO tasks (text) VALUES (?)",
            (text,)
        )
        self.conn.commit()

        self.input_task.clear()
        self.get_tasks()


    def get_tasks(self):
        self.task_list.clear()

        self.cursor.execute("SELECT id, text FROM tasks")
        tasks = self.cursor.fetchall()

        for task_id, text in tasks:
            self.task_list.addItem(f"{task_id}. {text}")


    def delete_task(self):
        selected_item = self.task_list.currentItem()

        if not selected_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу!")
            return

        task_text = selected_item.text()
        task_id = int(task_text.split(".")[0])

        self.cursor.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        self.conn.commit()
        self.get_tasks()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


    