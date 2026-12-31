import QtQuick
import QtQuick.Layouts
import RoverApp 1.0

Rectangle {
    Layout.preferredHeight: 25
    Layout.fillWidth: true
    color: AppState.gamepad_enabled ? '#ab6868' : '#981313'

    RowLayout {
        Text {
            text: "Control scheme: " + AppState.control_scheme_name
        }

        Text {
            text: "TCP: " + AppState.tcp_connection
        }

        Text {
            text: "UDP: " + AppState.udp_connection
        }
    }



    
}
