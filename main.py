from random import randint, shuffle
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QVBoxLayout, QHBoxLayout,
    QLabel, QGroupBox,
    QRadioButton, QPushButton, QButtonGroup,
    QTextEdit, QLineEdit, QListWidget
)
from PyQt5.QtCore import Qt

app = QApplication([])
window = QWidget()
window.setWindowTitle('АнИмЕфКаааа')
window.resize(800, 500)

textt = QTextEdit()
textt.setStyleSheet('border:0.5px solid black')
textt.setPlaceholderText('Введите описание аниме')

spisk = QListWidget()
spisk.addItem('Фрирен')
spisk.addItem('Атака Титанов')
add = QPushButton('Добавить аниме')
dell = QPushButton('Удалить аниме')
obn = QPushButton('Обновить описание')

jenr = QListWidget()
tags = QLineEdit()
tags.setPlaceholderText('Введите жанр....................')
add_jenr = QPushButton('Добавить жанр')
dell_jenr = QPushButton('Удалить жанр')
search_anime = QPushButton('Поиск')
line1 = QHBoxLayout()
line2 = QHBoxLayout()
line3 = QHBoxLayout()
line4 = QHBoxLayout()
line5 = QHBoxLayout()
line6 = QHBoxLayout()
line7 = QHBoxLayout()
main_line1 = QHBoxLayout()
main_line2 = QVBoxLayout()
main_line3 = QVBoxLayout()

main_line2.addWidget(textt)
main_line3.addLayout(line1)
main_line3.addLayout(line2)
main_line3.addLayout(line7)
main_line3.addLayout(line3)
main_line3.addLayout(line4)
main_line3.addLayout(line5)
main_line3.addLayout(line6)
line1.addWidget(spisk)
line2.addWidget(add)
line2.addWidget(dell)
line3.addWidget(jenr)
line4.addWidget(tags)
line5.addWidget(add_jenr)
line5.addWidget(dell_jenr)
line7.addWidget(obn)
line6.addWidget(search_anime)
window.setLayout(main_line1)
main_line1.addLayout(main_line2)
main_line1.addLayout(main_line3)

window.show()
app.exec()