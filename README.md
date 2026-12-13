# QtPyBuilder

QtPyBuilder 是一个面向 Python 的链式 Qt 控件构建库。用流式调用创建 `QWidget`、`QLabel`、`QLineEdit`、`QComboBox`、`QSpinBox`、`QPushButton`、`QFont` 以及常用布局，最后通过 `build()` 取出原生 Qt 对象。

> 项目目标是同时支持 PyQt 和 PySide。目前仅支持 **PySide6**，尚未适配 PyQt。

## 安装

需要 Python 3.11 及以上版本和 PySide6 6.12.1 及以上版本。

安装和导入都使用 `QtPyBuilder`，导入时请注意大小写。

```bash
uv add QtPyBuilder
```

或使用 pip：

```bash
pip install QtPyBuilder
```

## 快速开始

创建控件前，先创建一个 `QApplication` 实例。

```python
from PySide6.QtWidgets import QApplication

from QtPyBuilder import QFontBuilder, QLabelBuilder

app = QApplication([])

font = QFontBuilder().setFamily("PingFang SC").setPointSize(14).setBold(True).build()

label = (
    QLabelBuilder()
    .setText("Hello, QtPyBuilder!")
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
from QtPyBuilder import QLabelBuilder, QFormLayoutBuilder, FormRow
```

## 表单布局示例

```python
from PySide6.QtWidgets import QApplication

from QtPyBuilder import (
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

## 本地开发

```bash
uv sync
uv build
```

`.python-version` 固定的是本地开发解释器版本；发行包本身支持 Python 3.11 及以上。
