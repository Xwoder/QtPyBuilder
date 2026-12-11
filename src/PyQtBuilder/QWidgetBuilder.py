from typing import Self

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QWidget


class QWidgetBuilder:
    _widget: QWidget

    def __init__(self):
        self._widget = QWidget()

    def setMaximumWidth(self, width: int) -> Self:
        widget = self._widget
        widget.setMaximumWidth(width)
        return self

    def setMaximumHeight(self, height: int) -> Self:
        widget = self._widget
        widget.setMaximumHeight(height)
        return self

    def setMinimumWidth(self, width: int) -> Self:
        widget = self._widget
        widget.setMinimumWidth(width)
        return self

    def setMinimumHeight(self, height: int) -> Self:
        widget = self._widget
        widget.setMinimumHeight(height)
        return self

    def setFixedWidth(self, width: int) -> Self:
        widget = self._widget
        widget.setFixedWidth(width)
        return self

    def setFixedHeight(self, height: int) -> Self:
        widget = self._widget
        widget.setFixedHeight(height)
        return self

    def setEnabled(self, enabled: bool) -> Self:
        widget = self._widget
        widget.setEnabled(enabled)
        return self

    def setStyleSheet(self, styleSheet: str) -> Self:
        widget = self._widget
        widget.setStyleSheet(styleSheet)
        return self

    def setFont(self, font: QFont) -> Self:
        widget = self._widget
        widget.setFont(font)
        return self

    def build(self) -> QWidget:
        widget = self._widget
        return widget
