import typing
from typing import Self

from PySide6.QtWidgets import QHBoxLayout, QLayout, QWidget


class QHBoxLayoutBuilder:
    __layout: QHBoxLayout

    def __init__(self):
        layout: QHBoxLayout = QHBoxLayout()
        self.__layout = layout

    def build(self) -> QHBoxLayout:
        layout: QHBoxLayout = self.__layout
        return layout

    def addWidget(self, widget: QWidget) -> Self:
        layout = self.__layout
        layout.addWidget(widget)
        return self

    def addWidgets(self, widgets: typing.Sequence[QWidget]) -> Self:
        layout: QHBoxLayout = self.__layout
        for widget in widgets:
            layout.addWidget(widget)
        return self

    def addLayouts(self, widgets: typing.Sequence[QLayout]) -> Self:
        layout: QHBoxLayout = self.__layout
        for widget in widgets:
            layout.addLayout(widget)
        return self

