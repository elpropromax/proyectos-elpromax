from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QListWidget, QLineEdit, QTextEdit, QInputDialog, QHBoxLayout, QVBoxLayout, QFormLayout

import json

app = QApplication([])

notes = {
    "Introducción" :{
        "texto":"Bienvenido a mi editor, puedes crear una nota y guardarla",
        "etiquetas": ["Bienvenida", "introduccion"]
    }
}
with open ("notes_datas.json", "w", encoding="UTF-8") as file:
    json.dump(notes, file)

notes_win = QWidget()
notes_win.setWindowTitle('Smart Notes')
notes_win.resize(900, 600)

list_notes = QListWidget()
list_notes_label = QLabel('Lista de notas')

button_note_create = QPushButton('Crear nota')
button_note_del = QPushButton('Eliminar nota')
button_note_save = QPushButton('Guardar nota')

list_tags_label = QLabel('Lista de etiquetas')
list_tags = QListWidget()
field_tag = QLineEdit('')
field_tag.setPlaceholderText('Ingresar etiqueta...')
button_add_tag = QPushButton('Agregar etiqueta')
button_del_tag = QPushButton('Eliminar etiqueta')
button_search = QPushButton('Buscar etiqueta')

field_text = QTextEdit()

layout_notes = QHBoxLayout()
col_1 = QVBoxLayout()
col_2 = QVBoxLayout()

col_1.addWidget(field_text)

col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)

row_1 = QHBoxLayout()
row_1.addWidget(button_note_create)
row_1.addWidget(button_note_del)

col_2.addLayout(row_1)
col_2.addWidget(button_note_save)

col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)

row_2 = QHBoxLayout()
row_2.addWidget(button_add_tag)
row_2.addWidget(button_del_tag)

col_2.addLayout(row_2)
col_2.addWidget(button_search)

layout_notes.addLayout(col_1, stretch = 2)
layout_notes.addLayout(col_2, stretch = 1)

notes_win.setLayout(layout_notes)
notes_win.show()

def show_note():
    key = list_notes.selectedItems()[0].text()
    field_text.setText(notes[key]["texto"])
    list_tags.clear()
    list_tags.addItems(notes[key]["etiquetas"])

def add_note():
    note_name, ok = QInputDialog.getText(notes_win, "Añadir nota", "Nombre de nota: ")
    if ok and note_name != "":
        notes[note_name] = {"texto" : "", "etiquetas" : []}
        list_notes.addItem(note_name)

list_notes.itemClicked.connect(show_note)
button_note_create.clicked.connect(add_note)

def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]["texto"] = field_text.toPlainText()
        with open("notes_datas.json", "w") as file:
            json.dump(notes, file, sort_keys=True)
    else:
        print("¡La nota para guardar no está seleccionada!")
    
button_note_save.clicked.connect(save_note)

def del_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        del notes[key]
        list_notes.clear()
        list_tags.clear()
        field_text.clear()
        list_notes.addItems(notes)
        with open("notes_datas.json", "w") as file:
            json.dump(notes, file, sort_keys=True)
    else:
        print("¡La nota para eliminar no está seleccionada!")
button_note_del.clicked.connect(del_note)

def add_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = field_tag.text()
        if not tag in notes[key]["etiquetas"]:
            notes[key]["etiquetas"].append(tag)
            list_tags.addItem(tag)
            field_tag.clear()
        with open("notes_datas.json", "w") as file:
            json.dump(notes, file, sort_keys=True)
    else:
        print("¡No hay una nota seleccionada para añadir la etiqueta!")
button_add_tag.clicked.connect(add_tag)

def del_tag():
    if list_tags.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = list_tags.selectedItems()[0].text()
        notes[key]["etiquetas"].remove(tag)
        list_tags.clear()
        list_tags.addItems(notes[key]["etiquetas"])
        with open("notes_datas.son", "w") as file:
            json.dump(notes, file, sort_keys=True)
    else:
        print("¡La etiqueta a ser eliminada no está seleccionada!")
button_del_tag.clicked.connect(del_tag)

def search_tag():
    tag = field_tag.text()
    if button_search.text() == "Buscar notas por etiqueta" and tag:
        notes_filtered = {}
        for note in notes:
            if tag in notes[note]["etiquetas"]:
                notes_filtered[note]=notes[note]
        button_search.setText("Reestablecer búsqueda")
    elif button_search.text() == "Reestablecer búsqueda":
        field_tag.clear()
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes)
        button_search.setText("Buscar notas por etiqueta")
    else:
        pass

with open("notes_datas.json", "r") as file:
    notes = json.load(file)
list_notes.addItems(notes)
app.exec()

