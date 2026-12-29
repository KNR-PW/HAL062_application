from connections import RoverAPI
from enums import ControlScheme, InputAction
from inputs import InputState
from PySide6.QtCore import QObject, QTimer, Signal, Slot

ROVER_WIDTH = 0.91


class RoverLogic(QObject):
    speedSignal = Signal(float, float)

    def __init__(
        self,
        api: RoverAPI,
        input_state: InputState,
        axes: dict[InputAction, float],
        buttons: dict[InputAction, bool],
        parent=None,
    ):
        super().__init__(parent)
        self.api = api
        self.input_state = input_state
        self.axes = axes
        self.buttons = buttons

        self._timer = QTimer(self)
        self._timer.timeout.connect(self.update)
        self._timer.start(50)

        self.sticky_keys = self.buttons.copy()
        self.key_turn = 0
        self.key_speed = 0

    @Slot(InputAction, bool)
    def handle_action_signal(self, action, state): ...

    @Slot()
    def handle_control_scheme_change(self):
        if self.speed_l != 0 or self.speed_r != 0:
            self.api.set_speed(0, 0)
            self.key_speed = 0
            self.key_turn = 0

    def _calculate_gamepad_speed(self):
        lt_value = self.axes[InputAction.JOY_LT]
        rt_value = self.axes[InputAction.JOY_RT]
        joy_ls_x_value = -self.axes[InputAction.JOY_LS_X]

        if lt_value > 0 and rt_value > 0:  # e-brake on screenshot
            print("e-brake triggered")
            return [0.0, 0.0]

        spd_lin = rt_value - lt_value
        spd_ang = joy_ls_x_value / 3

        return [spd_lin, spd_ang]

    def _calculate_wasd_speed(self):
        ACCELERATION_STEP = 0.05  # Replaces / 10
        TURN_SCALAR = 1 / 6  # Replaces / 6
        MAX_SPEED = 1.0

        forward = self.buttons[InputAction.MAIN_FORWARD] * ACCELERATION_STEP
        backward = -self.buttons[InputAction.MAIN_BACKWARD] * ACCELERATION_STEP
        left = self.buttons[InputAction.MAIN_LEFT]
        right = -self.buttons[InputAction.MAIN_RIGHT]

        self.key_turn = (left + right) * TURN_SCALAR

        if forward and backward:
            acceleration = backward if self.key_speed >= 0 else forward
        else:
            acceleration = backward + forward

        target_speed = self.key_speed + acceleration
        target_speed = max(-MAX_SPEED, min(MAX_SPEED, target_speed))

        crossed_zero_backward = target_speed < 0 <= self.key_speed
        crossed_zero_forward = target_speed > 0 >= self.key_speed

        was_holding_backward = self.sticky_keys[InputAction.MAIN_BACKWARD]
        was_holding_forward = self.sticky_keys[InputAction.MAIN_FORWARD]

        if (crossed_zero_backward and was_holding_backward) or (
            crossed_zero_forward and was_holding_forward
        ):
            self.key_speed = 0.0
        else:
            self.key_speed = target_speed

        self.sticky_keys = self.buttons.copy()

    def _handle_chasis(self):
        if self.input_state.control_scheme != ControlScheme.CHASIS:
            return

        if self.buttons[InputAction.E_BRAKE]:
            self.api.set_speed(0, 0)
            self.key_speed = 0
            self.key_turn = 0
            return

        if self.input_state.gamepad_enabled:
            spd_lin, spd_ang = self._calculate_gamepad_speed()
            self.key_speed = 0
            self.key_turn = 0

        else:
            self._calculate_wasd_speed()
            spd_lin, spd_ang = self.key_speed, self.key_turn

        self.speed_l = spd_lin - spd_ang * (ROVER_WIDTH / 2)
        self.speed_r = spd_lin + spd_ang * (ROVER_WIDTH / 2)

        max_magnitude = max(abs(self.speed_l), abs(self.speed_r))
        if max_magnitude > 1.0:
            self.speed_l = self.speed_l / max_magnitude
            self.speed_r = self.speed_r / max_magnitude

        self.speedSignal.emit(self.speed_l, self.speed_r)
        self.api.set_speed(self.speed_l, self.speed_r)
        print(self.speed_l, self.speed_r)

    def update(self):
        self._handle_chasis()
