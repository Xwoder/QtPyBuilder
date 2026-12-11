from typing import Self

from PySide6.QtGui import QFont


class QFontBuilder:
    __font: QFont | None

    def __init__(self):
        super().__init__()

        control: QFont = QFont()
        self.__font = control

    def setPointSize(self, size: int) -> Self:
        font = self.__font
        font.setPointSize(size)
        return self

    def setFamily(self, family: str) -> Self:
        font = self.__font
        font.setFamily(family)
        return self

    def setBold(self, bold: bool) -> Self:
        font = self.__font
        font.setBold(bold)
        return self

    def setItalic(self, italic: bool) -> Self:
        font = self.__font
        font.setItalic(italic)
        return self

    def setUnderline(self, underline: bool) -> Self:
        font = self.__font
        font.setUnderline(underline)
        return self

    def setFamilies(self, families: list[str]) -> Self:
        font = self.__font
        font.setFamilies(families)
        return self

    def build(self) -> QFont:
        font = self.__font
        return font
