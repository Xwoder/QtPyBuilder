from typing import Self

from PySide6.QtWidgets import QComboBox

from QtPyBuilder.QWidgetBuilder import QWidgetBuilder


# noinspection PyTypeChecker
class QComboBoxBuilder(QWidgetBuilder):

    def __init__(self, items: list[str]):
        super().__init__()

        widget: QComboBox = QComboBox()
        widget.addItems(items)
        self._widget = widget

    def setPlaceholderText(self, text: str) -> Self:
        widget: QComboBox = self._widget
        widget.setPlaceholderText(text)
        return self

    def setCurrentIndex(self, index: int) -> Self:
        widget: QComboBox = self._widget
        widget.setCurrentIndex(index)
        return self

    def setCurrentText(self, text: str) -> Self:
        widget: QComboBox = self._widget
        widget.setCurrentText(text)
        return self

    def setEditable(self, editable: bool) -> Self:
        widget: QComboBox = self._widget
        widget.setEditable(editable)
        return self

    def build(self) -> QComboBox:
        return self._widget