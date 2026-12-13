from typing import Any, Self

from PySide6.QtWidgets import QPushButton

from QtPyBuilder.QWidgetBuilder import QWidgetBuilder


# noinspection PyTypeChecker
class QPushButtonBuilder(QWidgetBuilder):

    def __init__(self):
        super().__init__()

        control: QPushButton = QPushButton()
        self._widget = control

    def setText(self, text: str) -> Self:
        widget: QPushButton = self._widget
        widget.setText(text)
        return self

    def setProperty(self, key: str | None, value: Any) -> Self:
        widget: QPushButton = self._widget
        widget.setProperty(key, value)
        return self

    def setAutoExclusive(self, autoExclusive: bool) -> Self:
        widget: QPushButton = self._widget
        widget.setAutoExclusive(autoExclusive)
        return self

    def setCheckable(self, checkable: bool) -> Self:
        widget: QPushButton = self._widget
        widget.setCheckable(checkable)
        return self

    def setMinimumHeight(self, height: int) -> Self:
        widget = self._widget
        widget.setMinimumHeight(height)
        return self

    def build(self) -> QPushButton:
        widget = self._widget
        return widget
