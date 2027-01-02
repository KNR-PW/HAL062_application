import QtQuick 2.15
import QtQuick.Layouts 1.15
import RoverApp 1.0

Rectangle {
    id: root
    width: 500
    height: 400
    color: "#2b2b2b"

    // Telemetry overlay
    Column {
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.margins: 15
        spacing: 5

        Text { text: "Chassis View"; color: "white"; font.bold: true; font.pixelSize: 16 }
        Text { text: "Speed: " + RoverState.speed_l.toFixed(2); color: root.currentSpeed >= 0 ? "#00ff00" : "#ff3333" }
        Text { text: "Turn:  " + RoverState.speed_r.toFixed(2); color: "cyan" }
    }

    // Gauges Container
    Row {
        anchors.centerIn: parent
        spacing: 60

        // 1. Vertical Speed Gauge
        Column {
            spacing: 10
            anchors.verticalCenter: parent.verticalCenter

            Text { 
                text: "Speed left"
                color: "gray"
                font.pixelSize: 12
                anchors.horizontalCenter: parent.horizontalCenter 
            }

            Rectangle {
                id: leftSpeedGauge
                width: 40
                height: 200
                color: "#1e1e1e"
                border.color: "#444"
                border.width: 2
                radius: 4
                anchors.horizontalCenter: parent.horizontalCenter

                // Center deadzone line
                Rectangle {
                    width: parent.width
                    height: 2
                    color: "#666"
                    anchors.centerIn: parent
                }

                // Dynamic fill indicator
                Rectangle {
                    width: parent.width - 4
                    anchors.horizontalCenter: parent.horizontalCenter
                    
                    // Height is proportional to the absolute speed value
                    height: Math.abs(RoverState.speed_l) * ((leftSpeedGauge.height - 4) / 2)
                    
                    // If positive, draw from center UP. If negative, draw from center DOWN.
                    y: RoverState.speed_l >= 0 
                        ? (leftSpeedGauge.height / 2) - height 
                        : (leftSpeedGauge.height / 2)
                        
                    // Green for throttle, Red for reverse/brake
                    color: RoverState.speed_l >= 0 ? "#00ff00" : "#ff3333"
                    radius: 2

                }
            }
        }

                // 1. Vertical Speed Gauge
        Column {
            spacing: 10
            anchors.verticalCenter: parent.verticalCenter

            Text { 
                text: "Speed right"
                color: "gray"
                font.pixelSize: 12
                anchors.horizontalCenter: parent.horizontalCenter 
            }

            Rectangle {
                id: rightSpeedGauge
                width: 40
                height: 200
                color: "#1e1e1e"
                border.color: "#444"
                border.width: 2
                radius: 4
                anchors.horizontalCenter: parent.horizontalCenter

                // Center deadzone line
                Rectangle {
                    width: parent.width
                    height: 2
                    color: "#666"
                    anchors.centerIn: parent
                }

                // Dynamic fill indicator
                Rectangle {
                    width: parent.width - 4
                    anchors.horizontalCenter: parent.horizontalCenter
                    
                    // Height is proportional to the absolute speed value
                    height: Math.abs(RoverState.speed_r) * ((rightSpeedGauge.height - 4) / 2)
                    
                    // If positive, draw from center UP. If negative, draw frospeedGaugem center DOWN.
                    y: RoverState.speed_r >= 0 
                        ? (rightSpeedGauge.height / 2) - height 
                        : (rightSpeedGauge.height / 2)
                        
                    // Green for throttle, Red for reverse/brake
                    color: RoverState.speed_r >= 0 ? "#00ff00" : "#ff3333"
                    radius: 2

                }
            }
        }

    }
}