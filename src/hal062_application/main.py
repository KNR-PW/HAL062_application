# Copyright (C) 2022 The Qt Company Ltd.
# SPDX-License-Identifier: LicenseRef-Qt-Commercial OR BSD-3-Clause
from __future__ import annotations

import sys

import connections
import inputs
import rover_logic
from appconfig import settings
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

if __name__ == "__main__":
    app = QGuiApplication(sys.argv)

    rover_connection = connections.TcpClient(settings.rover_ip, settings.rover_port)

    input_state = inputs.InputState()
    input_manager = inputs.InputManager(input_state)
    kb_filter = inputs.GlobalKeyboardFilter(input_manager)
    app.installEventFilter(kb_filter)

    gamepad_thread = inputs.GamepadWorker()
    gamepad_thread.button_pressed.connect(input_manager.handle_gamepad_button)
    gamepad_thread.axis_moved.connect(input_manager.handle_gamepad_axis)

    gamepad_thread.gamepad_connected.connect(input_state.handle_gamepad_connected)
    gamepad_thread.gamepad_inactive.connect(input_state.handle_gamepad_inactive)

    gamepad_thread.start()

    rover_api = connections.RoverAPI()
    rover_api.commandSignal.connect(rover_connection.send_command)

    rover_logic = rover_logic.RoverLogic(
        rover_api, input_state, input_manager.axes, input_manager.buttons
    )
    input_manager.actionSignal.connect(rover_logic.handle_action_signal)
    input_state.control_schemeChanged.connect(rover_logic.handle_control_scheme_change)

    app.aboutToQuit.connect(gamepad_thread.stop)

    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("inputManager", input_manager)
    engine.rootContext().setContextProperty("inputState", input_state)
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
