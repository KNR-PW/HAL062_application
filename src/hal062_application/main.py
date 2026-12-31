# Copyright (C) 2022 The Qt Company Ltd.
# SPDX-License-Identifier: LicenseRef-Qt-Commercial OR BSD-3-Clause
from __future__ import annotations

import sys

import connections
import inputs
import rover_logic
import state
from PySide6.QtCore import QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine, qmlRegisterSingletonInstance


def app_loop():
    rover_state.apply_snapshot()
    app_state.update_connecion_state(rover_tcp_connection.is_connected, False)


if __name__ == "__main__":
    app = QGuiApplication(sys.argv)

    rover_tcp_connection = connections.TcpClient()

    app_state = state.AppState()
    input_manager = inputs.InputManager(app_state)
    kb_filter = inputs.GlobalKeyboardFilter(input_manager)
    app.installEventFilter(kb_filter)

    gamepad_thread = inputs.GamepadWorker()
    gamepad_thread.button_pressed.connect(input_manager.handle_gamepad_button)
    gamepad_thread.axis_moved.connect(input_manager.handle_gamepad_axis)

    gamepad_thread.gamepad_connected.connect(app_state.handle_gamepad_connected)
    gamepad_thread.gamepad_inactive.connect(app_state.handle_gamepad_inactive)

    gamepad_thread.start()

    rover_api = connections.RoverAPI()
    rover_api.commandSignal.connect(rover_tcp_connection.send_command)

    rover_logic = rover_logic.RoverLogic(
        rover_api, app_state, input_manager.axes, input_manager.buttons
    )
    input_manager.actionSignal.connect(rover_logic.handle_action_signal)
    app_state.control_schemeChanged.connect(rover_logic.handle_control_scheme_change)

    rover_state = state.RoverState(rover_logic)
    app_timer = QTimer()
    app_timer.start(100)
    app_timer.timeout.connect(app_loop)

    app.aboutToQuit.connect(gamepad_thread.stop)

    qmlRegisterSingletonInstance(
        state.AppState,
        "RoverApp",
        1,
        0,
        "AppState",  # pyright: ignore[reportArgumentType]
        app_state,
    )
    qmlRegisterSingletonInstance(
        state.RoverState,
        "RoverApp",
        1,
        0,
        "RoverState",  # pyright: ignore[reportArgumentType]
        rover_state,
    )

    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("inputManager", input_manager)
    # engine.rootContext().setContextProperty("roverConnection", rover_connection)
    # Add the current directory to the import paths and load the main module.
    engine.addImportPath(sys.path[-1])
    engine.loadFromModule("Static", "Main")

    # Make python read signals every 500ms so ctrl+C will work
    # signal.signal(signal.SIGINT, lambda sig, frame: app.quit())
    # timer = QTimer()
    # timer.start(500)
    # timer.timeout.connect(lambda: None)

    if not engine.rootObjects():
        sys.exit(-1)

    exit_code = app.exec()
    del engine
    sys.exit(exit_code)
