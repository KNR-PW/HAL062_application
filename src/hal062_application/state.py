from __future__ import annotations

import os
from ast import TypeVar
from typing import TYPE_CHECKING

from PySide6.QtQmlFeatures import computed

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"


from enums import ControlScheme
from PySide6.QtCore import Property, QObject, Signal, Slot

QML_IMPORT_NAME = "RoverApp"
QML_IMPORT_MAJOR_VERSION = 1

if TYPE_CHECKING:
    # 1. What Basedpyright sees (perfectly typed dummy decorator)
    from rover_logic import RoverLogic

    T = TypeVar("T")

    def auto_properties[T](cls: type[T]) -> type[T]: ...
else:
    # 2. What Python actually runs at runtime
    from PySide6.QtQmlFeatures import auto_properties


@auto_properties
class AppState(QObject):
    gamepad_connectedChanged = Signal()
    gamepad_enabledChanged = Signal()
    control_schemeChanged = Signal()
    tcp_connectionChanged = Signal()
    udp_connectionChanged = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.gamepad_connected = False
        self.gamepad_enabled = False
        self.control_scheme = ControlScheme.DISABLED
        self.tcp_connection = False
        self.udp_connection = False

    @computed("control_scheme")
    def control_scheme_name(self) -> str:
        return self.control_scheme.name.capitalize()

    @Slot(bool)
    def handle_gamepad_connected(self, state):
        self.gamepad_connected = state

    @Slot()
    def handle_gamepad_inactive(self):
        self.gamepad_enabled = False

    def update_connecion_state(self, tcp_state: bool, udp_state: bool):
        if self.tcp_connection != tcp_state:
            self.tcp_connection = tcp_state

        if self.udp_connection != udp_state:
            self.udp_connection = udp_state


class RoverState(QObject):
    chasisUpdated = Signal()

    def __init__(self, control_state: RoverLogic, parent=None):
        super().__init__(parent)
        self.control_state = control_state
        self._speed_l = 0.0
        self._speed_r = 0.0

    @staticmethod
    # check if any value from arr_to has a delta of more then "eps" compared to arr_from
    def _is_changed(arr_from: list, arr_to: list, eps: float = 1e-3):
        return any(abs(a - b) > eps for a, b in zip(arr_from, arr_to))

    @Property(float, notify=chasisUpdated)
    def speed_l(self):
        return self._speed_l

    @Property(float, notify=chasisUpdated)
    def speed_r(self):
        return self._speed_r

    def apply_snapshot(self):
        arr_from = [self._speed_l, self._speed_r]
        arr_to = [self.control_state.speed_l, self.control_state.speed_r]
        apply_chasis = self._is_changed(arr_from, arr_to)

        if apply_chasis:
            self._speed_l = self.control_state.speed_l
            self._speed_r = self.control_state.speed_r
            self.chasisUpdated.emit()
