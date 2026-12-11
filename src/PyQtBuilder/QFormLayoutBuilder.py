from typing import Self

from PySide6.QtWidgets import QFormLayout, QWidget


class FormRow:
    label: str | None
    widget: QWidget

    def __init__(self, *args):
        if len(args) not in (1, 2):
            raise ValueError("参数个数错误")

        self.label = args[0] if len(args) == 2 else None
        self.widget = args[-1]


class QFormLayoutBuilder:
    """
    QFormLayout构建器
    """
    __layout: QFormLayout

    def __init__(self):
        super().__init__()

        layout: QFormLayout = QFormLayout()
        self.__layout = layout

    def addRow(self, row: FormRow) -> Self:
        """
        添加一行元素

        :param row: 元素对象
        """
        if row.label is None:
            self.__layout.addRow(row.widget)
        else:
            self.__layout.addRow(row.label, row.widget)
        return self

    def addRows(self, rows: list[FormRow]) -> Self:
        """
        添加多个元素

        :param rows: 元素对象列表
        """
        for row in rows:
            self.addRow(row)
        return self

    def build(self) -> QFormLayout:
        """
        构建

        :return: QFormLayout
        """
        layout: QFormLayout = self.__layout
        return layout
