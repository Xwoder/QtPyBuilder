from typing import Self

from PySide6.QtWidgets import QSpinBox

from QtPyBuilder.QWidgetBuilder import QWidgetBuilder


# noinspection PyTypeChecker
class QSpinBoxBuilder(QWidgetBuilder):

    def __init__(self):
        super().__init__()

        control: QSpinBox = QSpinBox()
        self._widget = control

    def setValue(self, value: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setValue(value)
        return self

    def setFixedWidth(self, width: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setFixedWidth(width)
        return self

    def setMinimum(self, minimum: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setMinimum(minimum)
        return self

    def setMaximum(self, maximum: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setMaximum(maximum)
        return self

    def setSuffix(self, suffix: str) -> Self:
        widget: QSpinBox = self._widget
        widget.setSuffix(suffix)
        return self

    def setPrefix(self, prefix: str) -> Self:
        widget: QSpinBox = self._widget
        widget.setPrefix(prefix)
        return self

    def setSingleStep(self, step: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setSingleStep(step)
        return self

    def setRange(self, minimum: int, maximum: int) -> Self:
        widget: QSpinBox = self._widget
        widget.setRange(minimum, maximum)
        return self

    def build(self) -> QSpinBox:
        widget = self._widget
        return widget
