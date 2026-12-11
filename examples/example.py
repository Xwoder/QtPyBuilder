"""综合示例：在一个面板中同时展示基础控件与表单布局。"""

from PySide6.QtWidgets import QApplication, QGroupBox, QVBoxLayout, QWidget

from PyQtBuilder import (
    QComboBoxBuilder,
    QFontBuilder,
    QFormLayoutBuilder,
    QHBoxLayoutBuilder,
    QLabelBuilder,
    QLineEditBuilder,
    QPushButtonBuilder,
    QSpinBoxBuilder,
    QWidgetBuilder,
    FormRow,
)


def build_basic_section() -> QWidget:
    font = QFontBuilder().setFamily("PingFang SC").setPointSize(14).setBold(True).build()

    title = QLabelBuilder().setText("PyQtBuilder 基础示例").setFont(font).build()
    name = QLineEditBuilder().setPlaceholderText("请输入姓名").build()
    choice = QComboBoxBuilder(["PySide6", "Qt Widgets", "Python"]).setCurrentIndex(0).build()
    age = QSpinBoxBuilder().setRange(0, 120).setValue(18).setSuffix(" 岁").build()
    button = QPushButtonBuilder().setText("确定").setCheckable(True).build()

    container = QWidgetBuilder().build()
    layout = QHBoxLayoutBuilder().addWidgets([title, name, choice, age, button]).build()
    container.setLayout(layout)
    return container


def build_form_section() -> QWidget:
    username = QLineEditBuilder().setPlaceholderText("用户名").build()
    password = QLineEditBuilder().setPlaceholderText("密码").build()
    age = QSpinBoxBuilder().setRange(0, 120).setValue(18).build()

    form = (
        QFormLayoutBuilder()
        .addRow(FormRow("用户名", username))
        .addRow(FormRow("密码", password))
        .addRow(FormRow("年龄", age))
        .build()
    )

    ok = QPushButtonBuilder().setText("确定").build()
    cancel = QPushButtonBuilder().setText("取消").build()
    buttons = QHBoxLayoutBuilder().addWidgets([ok, cancel]).build()
    buttons_container = QWidgetBuilder().build()
    buttons_container.setLayout(buttons)

    container = QWidgetBuilder().build()
    outer = QVBoxLayout(container)
    outer.addLayout(form)
    outer.addWidget(buttons_container)
    return container


def create_section(title: str, content: QWidget) -> QGroupBox:
    group = QGroupBox(title)
    layout = QVBoxLayout(group)
    layout.addWidget(content)
    return group


def main() -> None:
    app = QApplication([])

    window = QWidgetBuilder().build()
    window.setWindowTitle("PyQtBuilder 示例")

    outer = QVBoxLayout(window)
    outer.addWidget(create_section("基础控件", build_basic_section()))
    outer.addWidget(create_section("表单布局", build_form_section()))

    window.resize(700, 340)
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
