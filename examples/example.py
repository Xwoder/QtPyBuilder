"""综合示例：在一个面板中同时展示基础控件与表单布局。"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QFormLayout, QFrame, QHBoxLayout, QLabel, QLineEdit,
    QVBoxLayout, QWidget,
)

from PyQtBuilder import (
    FormRow,
    QComboBoxBuilder,
    QFontBuilder,
    QFormLayoutBuilder,
    QHBoxLayoutBuilder,
    QLabelBuilder,
    QLineEditBuilder,
    QPushButtonBuilder,
    QSpinBoxBuilder,
    QWidgetBuilder,
)

STYLE = """
QWidget#window { background: #f1f5f9; }
QLabel { color: #35465c; font-size: 14px; }
QFrame#header { background: #152d42; border-radius: 16px; }
QLabel#title { color: white; font-size: 26px; }
QLabel#subtitle { color: #bdd2df; }
QLabel#badge {
    background: #214951; color: #86efda; border-radius: 12px;
    padding: 5px 12px; font-size: 12px; font-weight: bold;
}
QFrame#card { background: white; border: 1px solid #dce5ed; border-radius: 14px; }
QLabel#number {
    background: #ddf6f0; color: #087568; border-radius: 7px;
    font-size: 13px; font-weight: bold;
}
QLabel#heading { color: #152d42; font-size: 17px; font-weight: bold; }
QLineEdit, QComboBox, QSpinBox {
    background: #f8fafc; color: #20344a; border: 1px solid #ccd8e3;
    border-radius: 8px; padding: 0 10px; min-height: 38px;
    font-size: 14px; selection-background-color: #087c71;
    selection-color: white; placeholder-text-color: #728296;
}
QLineEdit:hover, QComboBox:hover, QSpinBox:hover { border-color: #8ea6b9; }
QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
    background: white; border-color: #079485;
}
QComboBox QAbstractItemView {
    background: white; color: #20344a; selection-background-color: #087c71;
    selection-color: white;
}
QPushButton {
    background: #087c71; color: white; border: 1px solid transparent;
    border-radius: 8px; min-height: 38px; min-width: 88px;
    font-size: 14px; font-weight: bold;
}
QPushButton:hover { background: #096b64; }
QPushButton:pressed, QPushButton:checked { background: #154950; }
QPushButton#cancel { background: white; color: #40556b; border-color: #ccd8e3; }
QPushButton#cancel:hover { background: #edf3f7; }
QPushButton:focus, QPushButton#cancel:focus { border-color: #42cbb5; }
"""


def build_basic_section() -> QWidget:
    name = QLineEditBuilder().setPlaceholderText("请输入姓名").build()
    choice = QComboBoxBuilder(["PySide6", "Qt Widgets", "Python"]).setCurrentIndex(0).build()
    age = QSpinBoxBuilder().setRange(0, 120).setValue(18).setSuffix(" 岁").build()
    age.setMinimumWidth(104)
    button = QPushButtonBuilder().setText("确定").setCheckable(True).build()

    container = QWidgetBuilder().build()
    layout = QHBoxLayoutBuilder().addWidgets([name, choice, age, button]).build()
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(12)
    layout.setStretch(0, 3)
    layout.setStretch(1, 2)
    container.setLayout(layout)
    return container


def build_form_section() -> QWidget:
    username = QLineEditBuilder().setPlaceholderText("请输入用户名").build()
    password = QLineEditBuilder().setPlaceholderText("请输入密码").build()
    password.setEchoMode(QLineEdit.EchoMode.Password)
    age = QSpinBoxBuilder().setRange(0, 120).setValue(18).setSuffix(" 岁").build()

    form = (
        QFormLayoutBuilder()
        .addRow(FormRow("用户名", username))
        .addRow(FormRow("密码", password))
        .addRow(FormRow("年龄", age))
        .build()
    )
    form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
    form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    form.setHorizontalSpacing(28)
    form.setVerticalSpacing(14)

    ok = QPushButtonBuilder().setText("确定").build()
    cancel = QPushButtonBuilder().setText("取消").build()
    cancel.setObjectName("cancel")
    buttons = QHBoxLayoutBuilder().addWidgets([cancel, ok]).build()
    buttons.insertStretch(0)
    buttons.setSpacing(12)

    container = QWidgetBuilder().build()
    outer = QVBoxLayout(container)
    outer.setContentsMargins(0, 0, 0, 0)
    outer.setSpacing(20)
    outer.addLayout(form)
    outer.addLayout(buttons)
    return container


def create_section(number: str, title: str, content: QWidget) -> QFrame:
    card = QFrame()
    card.setObjectName("card")
    layout = QVBoxLayout(card)
    layout.setContentsMargins(24, 20, 24, 24)
    layout.setSpacing(16)
    heading = QHBoxLayout()
    index = QLabel(number)
    index.setObjectName("number")
    index.setFixedSize(30, 28)
    index.setAlignment(Qt.AlignmentFlag.AlignCenter)
    heading.addWidget(index)
    heading.setSpacing(10)
    heading.addWidget(QLabel(title, objectName="heading"), 1)
    layout.addLayout(heading)
    layout.addWidget(content)
    return card


def build_window() -> QWidget:
    window = QWidgetBuilder().build()
    window.setObjectName("window")
    window.setWindowTitle("PyQtBuilder 示例")
    window.setStyleSheet(STYLE)
    outer = QVBoxLayout(window)
    outer.setContentsMargins(24, 24, 24, 24)
    outer.setSpacing(16)

    header = QFrame()
    header.setObjectName("header")
    row = QHBoxLayout(header)
    row.setContentsMargins(24, 20, 24, 20)
    text = QVBoxLayout()
    font = QFontBuilder().setBold(True).build()
    title = QLabelBuilder().setText("PyQtBuilder").setFont(font).build()
    title.setObjectName("title")
    text.addWidget(title)
    text.addWidget(QLabel("链式构建示例 · 基础控件与表单布局", objectName="subtitle"))
    row.addLayout(text, 1)
    row.addWidget(QLabel("PySide6", objectName="badge"), 0, Qt.AlignmentFlag.AlignVCenter)
    outer.addWidget(header)
    outer.addWidget(create_section("01", "基础控件", build_basic_section()))
    outer.addWidget(create_section("02", "表单布局", build_form_section()))
    outer.addStretch()
    window.resize(720, window.sizeHint().height())
    return window


def main() -> None:
    app = QApplication([])
    app.setStyle("Fusion")
    window = build_window()
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
