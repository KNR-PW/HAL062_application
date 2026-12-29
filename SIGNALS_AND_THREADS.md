# Signals and Threads Map — HAL062 Application

Reference documentation of threads, `QObject` thread affinity, Qt signal/slot connections, timers, event filters, shared Main-Thread state, and QML bindings across `HAL062_application`.

---

## 1. Thread Inventory & `QObject` Affinity

Subclassing `QThread` does not move the `QThread` object itself onto the new thread; only `run()` executes on the worker thread. `GamepadWorker` is instantiated on the Main Thread, so its `QObject` affinity remains on the Main Thread while `run()` executes on the background thread.

| Thread | Entry Point / Loop | Rate | Qt Event Loop? | Shutdown Hook | Objects / Code Executing on Thread |
|---|---|---|---|---|---|
| **Main (GUI) Thread** | `QGuiApplication.exec()` ([main.py](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L15-L61)) | Event-driven + 20 Hz `QTimer` | Yes | Process exit | `app`, `rover_connection` (`TcpClient` + `QTcpSocket`), `input_state` (`InputState`), `input_manager` (`InputManager` incl. `axes` & `buttons` dicts), `kb_filter` (`GlobalKeyboardFilter`), `rover_api` (`RoverAPI`), `rover_logic` (`RoverLogic` + 50 ms `_timer`), `engine` (`QQmlApplicationEngine` + all QML), and the `gamepad_thread` `QObject` wrapper |
| **Gamepad Worker** (`QThread`) | `GamepadWorker.run()` ([inputs.py](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L192-L233)) | 10 Hz reconnect (`pygame.time.wait(100)`) / 60 Hz polling (`clock.tick(60)`) | No | `app.aboutToQuit` → `gamepad_thread.stop()` ([main.py](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L42)) | `pygame` init/polling, joystick connect/disconnect detection, idle timer (30 s at 60 Hz) |

---

## 2. Architecture Diagram

```mermaid
flowchart LR
    subgraph GW["Gamepad Worker Thread (run loop, 60 Hz)"]
        gp_run["GamepadWorker.run()"]
    end

    subgraph MAIN["Main / GUI Thread (Qt Event Loop)"]
        kb["GlobalKeyboardFilter.eventFilter()"]
        im["InputManager (owns axes & buttons dicts)"]
        is["InputState (@auto_properties)"]
        timer["RoverLogic._timer (QTimer, 50 ms)"]
        rl["RoverLogic (QObject)"]
        api["RoverAPI"]
        tcp["TcpClient / QTcpSocket"]
        qml_tb["TitleBar.qml"]
        qml_ch["Chasis.qml"]
    end

    gp_run -- "button_pressed (Queued, slot mismatch)" --> im
    gp_run -- "axis_moved (Queued)" --> im
    gp_run -- "gamepad_connected (Queued)" --> is
    gp_run -- "gamepad_inactive (Queued)" --> is

    kb -- "direct call: handle_key_press/release" --> im
    im -- "writes self.axes / self.buttons" --> rl
    im -- "actionSignal (Direct, stub)" --> rl
    is -- "control_schemeChanged (Direct)" --> rl
    is -. "property bindings" .-> qml_tb
    im -. "onGamepadSignal (signal removed)" .-> qml_ch

    timer -- "timeout (Direct, 20 Hz)" --> rl
    rl -- "direct call: set_speed()" --> api
    api -- "commandSignal (Direct)" --> tcp
    rl -- "speedSignal (unconnected)" --> unused["(no receiver)"]
```

---

## 3. Complete Signal & Connection Inventory

### 3.1 Python Signals (Custom & Qt Built-in)

| # | Emitter | Signal Signature | Defined | Receiver / Slot | Connected | Effective Delivery | Notes |
|---|---|---|---|---|---|---|---|
| 1 | `gamepad_thread` (`GamepadWorker`) | `button_pressed(int, bool)` | [inputs.py#L183](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L183) | `input_manager.handle_gamepad_button` | [main.py#L25](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L25) | Queued (GW → Main) | `@Slot(int)` at [inputs.py#L165](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L165) omits `bool`, while the method requires `(button_id, state)`. |
| 2 | `gamepad_thread` (`GamepadWorker`) | `axis_moved(int, float)` | [inputs.py#L184](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L184) | `input_manager.handle_gamepad_axis` | [main.py#L26](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L26) | Queued (GW → Main) | Normalizes `JOY_LT`/`JOY_RT` via `(1.0 + value) / 2.0` and writes `input_manager.axes`. |
| 3 | `gamepad_thread` (`GamepadWorker`) | `gamepad_connected(bool)` | [inputs.py#L185](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L185) | `input_state.handle_gamepad_connected` | [main.py#L28](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L28) | Queued (GW → Main) | Updates `input_state.gamepad_connected`. |
| 4 | `gamepad_thread` (`GamepadWorker`) | `gamepad_inactive()` | [inputs.py#L186](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L186) | `input_state.handle_gamepad_inactive` | [main.py#L29](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L29) | Queued (GW → Main) | Sets `input_state.gamepad_enabled = False`. |
| 5 | `input_manager` (`InputManager`) | `actionSignal(InputAction, bool)` | [inputs.py#L72](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L72) | `rover_logic.handle_action_signal` | [main.py#L39](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L39) | Direct (Main → Main) | Receiver at [rover_logic.py#L34-L35](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/rover_logic.py#L34-L35) is currently a stub (`...`). |
| 6 | `input_state` (`InputState`) | `control_schemeChanged()` | [inputs.py#L49](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L49) | `rover_logic.handle_control_scheme_change` | [main.py#L40](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L40) | Direct (Main → Main) | Zeroes speed if `speed_l`/`speed_r` are non-zero (attributes are only initialized once `_handle_chasis()` runs). Also drives `@computed` `control_scheme_name` in `TitleBar.qml`. |
| 7 | `input_state` (`InputState`) | `gamepad_connectedChanged()` | [inputs.py#L47](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L47) | *(no Python slot)* | — | — | Notify signal for `@auto_properties`. |
| 8 | `input_state` (`InputState`) | `gamepad_enabledChanged()` | [inputs.py#L48](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L48) | QML binding only | — | Direct (Main → Main) | Drives `TitleBar.qml` background `color` ([TitleBar.qml#L8](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/TitleBar.qml#L8)). |
| 9 | `rover_logic._timer` (`QTimer`, 50 ms) | `timeout()` | [rover_logic.py#L26-L28](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/rover_logic.py#L26-L28) | `rover_logic.update` | [rover_logic.py#L27](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/rover_logic.py#L27) | Direct (Main → Main) | Calls `_handle_chasis()` at 20 Hz; reads `input_state`, `axes`, and `buttons`. |
| 10 | `rover_api` (`RoverAPI`) | `commandSignal(int, list)` | [connections.py#L47](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/connections.py#L47) | `rover_connection.send_command` | [main.py#L34](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L34) | Direct (Main → Main) | Emitted by `RoverAPI.set_speed()` from `RoverLogic`. |
| 11 | `rover_logic` (`RoverLogic`) | `speedSignal(float, float)` | [rover_logic.py#L10](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/rover_logic.py#L10) | *(none)* | — | — | Emitted in `_handle_chasis()` at [rover_logic.py#L120](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/rover_logic.py#L120), unconnected. |
| 12 | `rover_connection.socket` (`QTcpSocket`) | `connected()` | Qt built-in | `rover_connection.on_connected` | [connections.py#L14](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/connections.py#L14) | Direct (Main → Main) | Logs connection success. |
| 13 | `rover_connection.socket` (`QTcpSocket`) | `errorOccurred(SocketError)` | Qt built-in | `rover_connection.on_error` | [connections.py#L16](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/connections.py#L16) | Direct (Main → Main) | Logs socket error string. |
| 14 | `rover_connection.socket` (`QTcpSocket`) | `readyRead()` | Qt built-in | *(commented out)* `on_ready_read` | [connections.py#L15](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/connections.py#L15) | — | Incoming telemetry disabled. |
| 15 | `app` (`QGuiApplication`) | `aboutToQuit()` | Qt built-in | `gamepad_thread.stop` | [main.py#L42](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L42) | Direct (Main → Main) | Sets `_running = False` and calls `wait()`. |
| 16 | `Chasis.qml` `Connections` | `onGamepadSignal(status, value)` | [Chasis.qml#L13-L21](file:///home/yurii/code/knr/HAL062_application/src/Static/Pages/Chasis.qml#L13-L21) | `inputManager` target | [Chasis.qml#L14](file:///home/yurii/code/knr/HAL062_application/src/Static/Pages/Chasis.qml#L14) | Unconnected | `InputManager.gamepadSignal` no longer exists; handler expects `"speed"`/`"turn"` strings. |

### 3.2 Shared Main-Thread State, Event Filter & QML Bindings

- **Shared dicts owned by `InputManager` (Main Thread only):**
  - `input_manager.axes` (`dict[InputAction, float]`, [inputs.py#L110-L117](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L110-L117)) — written by `InputManager.handle_gamepad_axis()`, passed by reference to `RoverLogic` ([main.py#L36-L38](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L36-L38)).
  - `input_manager.buttons` (`dict[InputAction, bool]`, [inputs.py#L119-L125](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L119-L125)) — written by `InputManager.handle_key_press()` / `handle_key_release()`, passed by reference to `RoverLogic` ([main.py#L36-L38](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L36-L38)).
- **`GlobalKeyboardFilter.eventFilter()`** ([inputs.py#L23-L42](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/inputs.py#L23-L42)) — installed on `app` ([main.py#L22](file:///home/yurii/code/knr/HAL062_application/src/hal062_application/main.py#L22)). Calls `input_manager.handle_key_press()` / `handle_key_release()` directly on the Main Thread and returns `True` for all non-repeat `KeyPress`/`KeyRelease` events.
- **`InputState` QML bindings** (exposed via context property `inputState`):
  - `gamepad_enabled` → [TitleBar.qml#L8](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/TitleBar.qml#L8) (`color`)
  - `control_scheme_name` (`@computed("control_scheme")`) → [TitleBar.qml#L11](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/TitleBar.qml#L11) (`text`)

### 3.3 QML-Only Signals (All Main Thread)

| Emitter | Signal | Connected At | Purpose |
|---|---|---|---|
| `SidebarButton` (`root`) | `selected(int index)` | [Main.qml#L47](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L47), [L58](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L58), [L69](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L69) | Sets `stackLayout.currentIndex = tabIndex`. ([SidebarButton.qml#L37](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/SidebarButton.qml#L37) emits `root.currentIndex` instead of `root.tabIndex`; `Main.qml` ignores `idx`.) |
| `SidebarButton` (`root`) | `detachRequested(string, Item, Item, Item)` | [Main.qml#L48](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L48), [L59](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L59), [L70](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L70) | Calls `mainWindow.detachTab(...)` to open a `FloatingWindow`. |
| `FloatingWindow` (`floatWin`) | `reattached(string, Item)` | [Main.qml#L123](file:///home/yurii/code/knr/HAL062_application/src/Static/Main.qml#L123) | Re-docks content item, re-enables sidebar button, calls `floatWin.destroy()`. |
| `FloatingWindow` (`floatWin`) | `closing` (Qt built-in) | [FloatingWindow.qml#L30](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/FloatingWindow.qml#L30) | Hides content and emits `reattached`. |
| `SidebarButton` `MouseArea` | `clicked` (Qt built-in) | [SidebarButton.qml#L37](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/SidebarButton.qml#L37) | Emits `root.selected(...)`. |
| `SidebarButton` `MenuItem` | `triggered` (Qt built-in) | [SidebarButton.qml#L31](file:///home/yurii/code/knr/HAL062_application/src/Static/Elements/SidebarButton.qml#L31) | Emits `root.detachRequested(...)`. |
