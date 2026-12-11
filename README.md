# PyQtBuilder

基于 **PySide6** 的链式 Qt 控件构建器工具库。用流式调用创建 `QWidget`、`QLabel`、`QLineEdit`、`QComboBox`、`QSpinBox`、`QPushButton`、`QFont` 以及常用布局，最后通过 `build()` 取出原生 Qt 对象。

> 发行包名是 `PyQtBuilder`（不区分大小写，规范化后为 `pyqtbuilder`），导入包名是 `PyQtBuilder`（区分大小写）。

## 安装

要求 Python 3.11 及以上，依赖 PySide 6.12.1 及以上。

```bash
uv add PyQtBuilder
```

或使用 pip：

```bash
pip install PyQtBuilder
```

## 快速开始

```python
from PySide6.QtWidgets import QApplication

from PyQtBuilder import QFontBuilder, QLabelBuilder

app = QApplication([])

font = QFontBuilder().setFamily("PingFang SC").setPointSize(14).setBold(True).build()

label = (
    QLabelBuilder()
    .setText("Hello, PyQtBuilder!")
    .setFont(font)
    .setStyleSheet("color: #2c3e50;")
    .build()
)

label.show()
app.exec()
```

所有 `set*` / `add*` 方法都返回 `Self`，因此可以连续调用；`build()` 返回对应的原生 Qt 对象。

## 可用构建器

| 类 | 构建对象 | 常用方法 |
| --- | --- | --- |
| `QWidgetBuilder` | `QWidget` | `setFixedWidth` / `setFixedHeight` / `setMinimumWidth` / `setMinimumHeight` / `setMaximumWidth` / `setMaximumHeight` / `setEnabled` / `setStyleSheet` / `setFont` |
| `QLabelBuilder` | `QLabel` | `setText` / `setFont` |
| `QLineEditBuilder` | `QLineEdit` | `setText` / `setPlaceholderText` / `setReadOnly` |
| `QComboBoxBuilder` | `QComboBox` | 构造时传入 `list[str]`，支持 `setPlaceholderText` / `setCurrentIndex` / `setCurrentText` / `setEditable` |
| `QSpinBoxBuilder` | `QSpinBox` | `setValue` / `setRange` / `setPrefix` / `setSuffix` / `setSingleStep` |
| `QPushButtonBuilder` | `QPushButton` | `setText` / `setCheckable` / `setAutoExclusive` / `setProperty` |
| `QFontBuilder` | `QFont` | `setFamily` / `setFamilies` / `setPointSize` / `setBold` / `setItalic` / `setUnderline` |
| `QFormLayoutBuilder` | `QFormLayout` | `addRow(FormRow(...))` / `addRows([...])` |
| `QHBoxLayoutBuilder` | `QHBoxLayout` | `addWidget` / `addWidgets` / `addLayouts` |

以上类以及 `FormRow` 都可以直接从顶层导入：

```python
from PyQtBuilder import QLabelBuilder, QFormLayoutBuilder, FormRow
```

## 表单布局示例

```python
from PySide6.QtWidgets import QApplication

from PyQtBuilder import (
    QFormLayoutBuilder,
    QLineEditBuilder,
    QSpinBoxBuilder,
    QWidgetBuilder,
    FormRow,
)

app = QApplication([])

name = QLineEditBuilder().setPlaceholderText("姓名").build()
age = QSpinBoxBuilder().setRange(0, 120).setValue(18).build()

form = (
    QFormLayoutBuilder()
    .addRow(FormRow("姓名", name))
    .addRow(FormRow("年龄", age))
    .build()
)

window = QWidgetBuilder().setFixedWidth(320).build()
window.setLayout(form)
window.show()
app.exec()
```

`FormRow` 支持两种写法：`FormRow(widget)` 添加不带标签的一行，`FormRow(label, widget)` 添加带标签的一行。

## 示例程序

`examples/` 目录提供一个可直接运行的综合示例：

```bash
python examples/example.py
```

窗口在一个面板中用两个分组区域同时展示常用控件的链式构建，以及 `FormRow` + `QFormLayoutBuilder` + `QHBoxLayoutBuilder` 的组合布局。

## 说明

- 本库绑定 **PySide6**，不要与 PyQt6 混用（两者的导入路径不同）。
- 创建控件前需要先创建 `QApplication`。
- 导入包名区分大小写，请使用 `PyQtBuilder`，而不是 `pyqtbuilder`。

## 本地开发

```bash
uv sync
uv build
```

`.python-version` 固定的是本地开发解释器版本；发行包本身支持 Python 3.11 及以上。
