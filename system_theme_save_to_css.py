import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QTextEdit, QComboBox, QCheckBox, QRadioButton, QProgressBar, QSlider, QLabel, QMainWindow, QVBoxLayout, QHBoxLayout, QGroupBox
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt
import json
from datetime import datetime

def get_color_info(palette, color_role, role_name):
    """Получить информацию о цвете в разных форматах"""
    color = palette.color(color_role)
    return {
        'name': role_name,
        'hex': color.name(),
        'rgb': f"rgb({color.red()}, {color.green()}, {color.blue()})",
        'rgba': f"rgba({color.red()}, {color.green()}, {color.blue()}, {color.alpha()})",
        'red': color.red(),
        'green': color.green(),
        'blue': color.blue(),
        'alpha': color.alpha()
    }

def generate_complete_css(palette):
    """Сгенерировать полный CSS файл со всеми настройками"""
    
    # Получаем все цвета из палитры
    color_roles = [
        (QPalette.ColorRole.Window, "Window", "Фон окон"),
        (QPalette.ColorRole.WindowText, "WindowText", "Текст окон"),
        (QPalette.ColorRole.Base, "Base", "Фон текстовых элементов"),
        (QPalette.ColorRole.AlternateBase, "AlternateBase", "Альтернативный фон"),
        (QPalette.ColorRole.ToolTipBase, "ToolTipBase", "Фон подсказок"),
        (QPalette.ColorRole.ToolTipText, "ToolTipText", "Текст подсказок"),
        (QPalette.ColorRole.Text, "Text", "Основной текст"),
        (QPalette.ColorRole.Button, "Button", "Фон кнопок"),
        (QPalette.ColorRole.ButtonText, "ButtonText", "Текст кнопок"),
        (QPalette.ColorRole.BrightText, "BrightText", "Яркий текст"),
        (QPalette.ColorRole.Light, "Light", "Светлый цвет"),
        (QPalette.ColorRole.Midlight, "Midlight", "Средне-светлый цвет"),
        (QPalette.ColorRole.Dark, "Dark", "Темный цвет"),
        (QPalette.ColorRole.Mid, "Mid", "Средний цвет"),
        (QPalette.ColorRole.Shadow, "Shadow", "Тень"),
        (QPalette.ColorRole.Highlight, "Highlight", "Выделение"),
        (QPalette.ColorRole.HighlightedText, "HighlightedText", "Текст выделения"),
        (QPalette.ColorRole.Link, "Link", "Ссылки"),
        (QPalette.ColorRole.LinkVisited, "LinkVisited", "Посещенные ссылки"),
    ]
    
    colors_info = {}
    for role, name, description in color_roles:
        colors_info[name] = get_color_info(palette, role, name)
        colors_info[name]['description'] = description
    
    # Генерируем CSS
    css = f"""/* 
 * Полный CSS файл с системными цветами
 * Сгенерировано: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
 * Системная тема: {colors_info['Window']['hex']} (Window background)
 */

/* ===== ОСНОВНЫЕ ЦВЕТА ===== */
QWidget {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
    font-family: system-ui;
}}

/* ===== ОКНА И ГЛАВНЫЕ ВИДЖЕТЫ ===== */
QMainWindow {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
}}

QDialog {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
}}

/* ===== КНОПКИ ===== */
QPushButton {{
    background-color: {colors_info['Button']['hex']};
    color: {colors_info['ButtonText']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    border-radius: 4px;
    padding: 8px 16px;
    font-weight: normal;
}}

QPushButton:hover {{
    background-color: {QColor(colors_info['Button']['hex']).lighter(110).name()};
    border: 1px solid {colors_info['Highlight']['hex']};
}}

QPushButton:pressed {{
    background-color: {QColor(colors_info['Button']['hex']).darker(110).name()};
}}

QPushButton:disabled {{
    background-color: {colors_info['Mid']['hex']};
    color: {colors_info['Dark']['hex']};
    border: 1px solid {colors_info['Shadow']['hex']};
}}

/* ===== ТЕКСТОВЫЕ ПОЛЯ ===== */
QLineEdit, QTextEdit, QPlainTextEdit {{
    background-color: {colors_info['Base']['hex']};
    color: {colors_info['Text']['hex']};
    border: 1px solid {colors_info['Mid']['hex']};
    border-radius: 3px;
    padding: 4px 8px;
    selection-background-color: {colors_info['Highlight']['hex']};
    selection-color: {colors_info['HighlightedText']['hex']};
}}

QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {{
    border: 1px solid {colors_info['Highlight']['hex']};
}}

/* ===== МЕТКИ ===== */
QLabel {{
    background-color: transparent;
    color: {colors_info['WindowText']['hex']};
}}

QLabel:disabled {{
    color: {colors_info['Dark']['hex']};
}}

/* ===== КНОПКИ-ПЕРЕКЛЮЧАТЕЛИ ===== */
QCheckBox, QRadioButton {{
    background-color: transparent;
    color: {colors_info['WindowText']['hex']};
    spacing: 8px;
}}

QCheckBox::indicator, QRadioButton::indicator {{
    width: 16px;
    height: 16px;
}}

QCheckBox::indicator {{
    border: 1px solid {colors_info['Dark']['hex']};
    background-color: {colors_info['Button']['hex']};
    border-radius: 2px;
}}

QCheckBox::indicator:checked {{
    background-color: {colors_info['Highlight']['hex']};
    border: 1px solid {colors_info['Highlight']['hex']};
}}

QCheckBox::indicator:disabled {{
    background-color: {colors_info['Mid']['hex']};
    border: 1px solid {colors_info['Shadow']['hex']};
}}

QRadioButton::indicator {{
    border: 1px solid {colors_info['Dark']['hex']};
    background-color: {colors_info['Button']['hex']};
    border-radius: 8px;
}}

QRadioButton::indicator:checked {{
    background-color: {colors_info['Highlight']['hex']};
    border: 1px solid {colors_info['Highlight']['hex']};
}}

/* ===== ВЫПАДАЮЩИЕ СПИСКИ ===== */
QComboBox {{
    background-color: {colors_info['Button']['hex']};
    color: {colors_info['ButtonText']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    border-radius: 3px;
    padding: 4px 8px;
}}

QComboBox:editable {{
    background-color: {colors_info['Base']['hex']};
}}

QComboBox::drop-down {{
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 20px;
    border-left: 1px solid {colors_info['Dark']['hex']};
}}

QComboBox::down-arrow {{
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 4px solid {colors_info['ButtonText']['hex']};
    width: 0px;
    height: 0px;
}}

QComboBox QAbstractItemView {{
    background-color: {colors_info['Base']['hex']};
    color: {colors_info['Text']['hex']};
    selection-background-color: {colors_info['Highlight']['hex']};
    selection-color: {colors_info['HighlightedText']['hex']};
}}

/* ===== ПРОГРЕСС-БАР ===== */
QProgressBar {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
    border: 1px solid {colors_info['Mid']['hex']};
    border-radius: 3px;
    text-align: center;
}}

QProgressBar::chunk {{
    background-color: {colors_info['Highlight']['hex']};
    border-radius: 2px;
}}

/* ===== ПОЛЗУНКИ ===== */
QSlider::groove:horizontal {{
    background-color: {colors_info['Mid']['hex']};
    height: 4px;
    border-radius: 2px;
}}

QSlider::handle:horizontal {{
    background-color: {colors_info['Button']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    width: 16px;
    height: 16px;
    border-radius: 8px;
    margin: -6px 0;
}}

QSlider::handle:horizontal:hover {{
    background-color: {QColor(colors_info['Button']['hex']).lighter(110).name()};
}}

QSlider::sub-page:horizontal {{
    background-color: {colors_info['Highlight']['hex']};
    border-radius: 2px;
}}

/* ===== ГРУППЫ ===== */
QGroupBox {{
    background-color: transparent;
    color: {colors_info['WindowText']['hex']};
    border: 1px solid {colors_info['Mid']['hex']};
    border-radius: 5px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 8px;
    background-color: {colors_info['Window']['hex']};
}}

/* ===== ПАНЕЛИ ИНСТРУМЕНТОВ ===== */
QToolBar {{
    background-color: {colors_info['Midlight']['hex']};
    border: none;
    spacing: 3px;
    padding: 2px;
}}

/* ===== СТРОКА СОСТОЯНИЯ ===== */
QStatusBar {{
    background-color: {colors_info['Midlight']['hex']};
    color: {colors_info['WindowText']['hex']};
}}

/* ===== ВКЛАДКИ ===== */
QTabWidget::pane {{
    background-color: {colors_info['Window']['hex']};
    border: 1px solid {colors_info['Mid']['hex']};
}}

QTabBar::tab {{
    background-color: {colors_info['Button']['hex']};
    color: {colors_info['ButtonText']['hex']};
    border: 1px solid {colors_info['Mid']['hex']};
    border-bottom: none;
    padding: 8px 16px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
}}

QTabBar::tab:selected {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
    border-bottom: 1px solid {colors_info['Window']['hex']};
    margin-bottom: -1px;
}}

QTabBar::tab:hover:!selected {{
    background-color: {QColor(colors_info['Button']['hex']).lighter(105).name()};
}}

/* ===== ПОДСКАЗКИ ===== */
QToolTip {{
    background-color: {colors_info['ToolTipBase']['hex']};
    color: {colors_info['ToolTipText']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    border-radius: 3px;
    padding: 4px 8px;
}}

/* ===== ТАБЛИЦЫ ===== */
QTableView, QTableWidget {{
    background-color: {colors_info['Base']['hex']};
    color: {colors_info['Text']['hex']};
    gridline-color: {colors_info['Mid']['hex']};
    alternate-background-color: {colors_info['AlternateBase']['hex']};
    selection-background-color: {colors_info['Highlight']['hex']};
    selection-color: {colors_info['HighlightedText']['hex']};
}}

QHeaderView::section {{
    background-color: {colors_info['Button']['hex']};
    color: {colors_info['ButtonText']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    padding: 4px 8px;
}}

/* ===== ДЕРЕВЬЯ ===== */
QTreeView, QTreeWidget {{
    background-color: {colors_info['Base']['hex']};
    color: {colors_info['Text']['hex']};
    alternate-background-color: {colors_info['AlternateBase']['hex']};
    selection-background-color: {colors_info['Highlight']['hex']};
    selection-color: {colors_info['HighlightedText']['hex']};
}}

/* ===== СПИСКИ ===== */
QListView, QListWidget {{
    background-color: {colors_info['Base']['hex']};
    color: {colors_info['Text']['hex']};
    alternate-background-color: {colors_info['AlternateBase']['hex']};
    selection-background-color: {colors_info['Highlight']['hex']};
    selection-color: {colors_info['HighlightedText']['hex']};
}}

/* ===== SCROLLBARS ===== */
QScrollBar:vertical {{
    background-color: {colors_info['Window']['hex']};
    width: 15px;
    margin: 0px;
}}

QScrollBar::handle:vertical {{
    background-color: {colors_info['Button']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
    border-radius: 4px;
    min-height: 20px;
}}

QScrollBar::handle:vertical:hover {{
    background-color: {QColor(colors_info['Button']['hex']).lighter(110).name()};
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    background: none;
}}

/* ===== МЕНЮ ===== */
QMenuBar {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
}}

QMenuBar::item {{
    background-color: transparent;
    padding: 4px 8px;
}}

QMenuBar::item:selected {{
    background-color: {colors_info['Highlight']['hex']};
    color: {colors_info['HighlightedText']['hex']};
}}

QMenu {{
    background-color: {colors_info['Window']['hex']};
    color: {colors_info['WindowText']['hex']};
    border: 1px solid {colors_info['Dark']['hex']};
}}

QMenu::item {{
    padding: 4px 16px;
}}

QMenu::item:selected {{
    background-color: {colors_info['Highlight']['hex']};
    color: {colors_info['HighlightedText']['hex']};
}}

QMenu::separator {{
    height: 1px;
    background-color: {colors_info['Mid']['hex']};
    margin: 4px 8px;
}}
"""

    # Создаем JSON файл с информацией о цветах (только строковые данные)
    colors_json = {
        "generated": datetime.now().isoformat(),
        "system_theme": {
            "window_background": colors_info['Window']['hex'],
            "window_text": colors_info['WindowText']['hex'],
            "button_background": colors_info['Button']['hex'],
            "button_text": colors_info['ButtonText']['hex']
        },
        "colors": colors_info
    }
    
    return css, colors_json

def save_css_files():
    """Создать приложение и сохранить CSS файлы"""
    app = QApplication(sys.argv)
    
    # Создаем тестовое окно для получения палитры
    window = QWidget()
    palette = window.palette()
    
    # Генерируем CSS и JSON
    css_content, colors_json = generate_complete_css(palette)
    
    # Сохраняем CSS файл
    with open("system_theme_complete.css", "w", encoding="utf-8") as f:
        f.write(css_content)
    
    # Сохраняем JSON файл с информацией о цветах
    with open("system_colors.json", "w", encoding="utf-8") as f:
        json.dump(colors_json, f, indent=2, ensure_ascii=False)
    
    # Создаем упрощенную версию для быстрого использования
    simple_css = f"""
/* Упрощенная версия системных стилей */
QWidget {{
    background-color: {palette.color(QPalette.ColorRole.Window).name()};
    color: {palette.color(QPalette.ColorRole.WindowText).name()};
    font-family: system-ui;
}}

QPushButton {{
    background-color: {palette.color(QPalette.ColorRole.Button).name()};
    color: {palette.color(QPalette.ColorRole.ButtonText).name()};
    border: 1px solid {palette.color(QPalette.ColorRole.Dark).name()};
    border-radius: 4px;
    padding: 8px 16px;
}}

QPushButton:hover {{
    background-color: {palette.color(QPalette.ColorRole.Button).lighter(110).name()};
}}

QLineEdit, QTextEdit {{
    background-color: {palette.color(QPalette.ColorRole.Base).name()};
    color: {palette.color(QPalette.ColorRole.Text).name()};
    border: 1px solid {palette.color(QPalette.ColorRole.Mid).name()};
    border-radius: 3px;
    padding: 4px 8px;
}}
"""
    
    with open("system_theme_simple.css", "w", encoding="utf-8") as f:
        f.write(simple_css)
    
    print("✅ Файлы успешно созданы!")
    print("📁 system_theme_complete.css - полная версия стилей")
    print("📁 system_theme_simple.css - упрощенная версия")
    print("📁 system_colors.json - информация о цветах в JSON")
    print(f"🎨 Основной цвет фона: {palette.color(QPalette.ColorRole.Window).name()}")
    print(f"🎨 Цвет кнопок: {palette.color(QPalette.ColorRole.Button).name()}")
    print(f"🎨 Цвет текста: {palette.color(QPalette.ColorRole.WindowText).name()}")
    
    # Показываем окно с предпросмотром
    preview_window = create_preview_window(palette)
    preview_window.show()
    
    sys.exit(app.exec())

def create_preview_window(palette):
    """Создать окно для предпросмотра стилей"""
    window = QMainWindow()
    window.setWindowTitle("Предпросмотр системных стилей")
    window.resize(600, 500)
    
    central_widget = QWidget()
    window.setCentralWidget(central_widget)
    
    layout = QVBoxLayout(central_widget)
    
    # Группа с кнопками
    button_group = QGroupBox("Кнопки")
    button_layout = QHBoxLayout()
    
    normal_btn = QPushButton("Обычная кнопка")
    disabled_btn = QPushButton("Отключенная кнопка")
    disabled_btn.setEnabled(False)
    
    button_layout.addWidget(normal_btn)
    button_layout.addWidget(disabled_btn)
    button_group.setLayout(button_layout)
    
    # Группа с полями ввода
    input_group = QGroupBox("Поля ввода")
    input_layout = QVBoxLayout()
    
    line_edit = QLineEdit()
    line_edit.setPlaceholderText("Поле ввода текста")
    text_edit = QTextEdit()
    text_edit.setPlaceholderText("Многострочное текстовое поле")
    
    input_layout.addWidget(line_edit)
    input_layout.addWidget(text_edit)
    input_group.setLayout(input_layout)
    
    # Группа с переключателями
    toggle_group = QGroupBox("Переключатели")
    toggle_layout = QHBoxLayout()
    
    checkbox = QCheckBox("Флажок")
    radio1 = QRadioButton("Вариант 1")
    radio2 = QRadioButton("Вариант 2")
    radio1.setChecked(True)
    
    toggle_layout.addWidget(checkbox)
    toggle_layout.addWidget(radio1)
    toggle_layout.addWidget(radio2)
    toggle_group.setLayout(toggle_layout)
    
    # Группа с другими элементами
    other_group = QGroupBox("Другие элементы")
    other_layout = QVBoxLayout()
    
    combo = QComboBox()
    combo.addItems(["Элемент 1", "Элемент 2", "Элемент 3"])
    
    progress = QProgressBar()
    progress.setValue(60)
    
    other_layout.addWidget(combo)
    other_layout.addWidget(progress)
    other_group.setLayout(other_layout)
    
    # Добавляем все группы в основной layout
    layout.addWidget(button_group)
    layout.addWidget(input_group)
    layout.addWidget(toggle_group)
    layout.addWidget(other_group)
    layout.addStretch()
    
    return window

if __name__ == "__main__":
    save_css_files()
