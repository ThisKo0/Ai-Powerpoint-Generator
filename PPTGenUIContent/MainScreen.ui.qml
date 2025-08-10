

/*
This is a UI file (.ui.qml) that is intended to be edited in Qt Design Studio only.
It is supposed to be strictly declarative and only uses a subset of QML. If you edit
this file manually, you might introduce QML code that is not supported by Qt Design Studio.
Check out https://doc.qt.io/qtcreator/creator-quick-ui-forms.html for details on .ui.qml files.
*/
import QtQuick
import QtQuick.Controls
import PPTGenUI
import QtQuick.Studio.DesignEffects

Rectangle {
    id: rectangle
    width: Constants.width
    height: Constants.height
    color: "#eee7f8"
    anchors.top: top

    Column {
        id: column
        width: 378
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        anchors.topMargin: 48
        anchors.bottomMargin: 48
        anchors.horizontalCenterOffset: 0
        spacing: 20
        transformOrigin: Item.Center
        anchors.horizontalCenter: parent.horizontalCenter

        Rectangle {
            id: rectangle1
            width: column.width
            height: 50
            color: "#dedcff"
            radius: 5
            transformOrigin: Item.Center
            anchors.horizontalCenter: parent.horizontalCenter

            Label {
                id: lblTitle
                color: "#050315"
                text: qsTr("PPT Generator")
                font.pixelSize: 18
                font.weight: Font.Bold
                anchors.centerIn: parent
            }
        }
        Rectangle {
            id: rectangle2
            x: 0
            y: rectangle1.height + column.spacing
            width: column.width
            height: (column.height) * 0.70
            color: "#dddbff"
            radius: 5
            scale: 1
            transformOrigin: Item.Center

            Label {
                id: lblNumSlide
                y: 24
                width: 92
                height: 25
                color: "#040316"
                text: qsTr("Number of Slides:")
                anchors.left: parent.left
                anchors.leftMargin: 8
                font.pixelSize: 12
                horizontalAlignment: Text.AlignLeft
                verticalAlignment: Text.AlignVCenter
                clip: true
            }

            Slider {
                id: sldCount
                x: 106
                y: 24
                width: 138
                height: 25
                value: 1
                property int slide_count: 1
                to: 10
                from: 1
                stepSize: 1
                snapMode: RangeSlider.SnapAlways

                Connections {
                    target: sldCount
                    function onValueChanged() {
                        sldCount.slide_count = sldCount.value
                        controller.SetSlideCount(sldCount.slide_count)
                    }
                }
            }

            Button {
                id: btnAddCount
                x: 250
                y: 24
                width: 25
                height: 25
                text: qsTr("+")
                font.bold: true
                font.pointSize: 12
                display: AbstractButton.TextOnly
                flat: true

                Connections {
                    target: btnAddCount
                    function onClicked() {
                        if (sldCount.slide_count > 9) {
                            sldCount.slide_count = 1
                            sldCount.value = sldCount.slide_count
                        } else {
                            sldCount.slide_count += 1
                            sldCount.value = sldCount.slide_count
                        }
                    }
                }
            }

            Button {
                id: btnSubCount
                x: 337
                y: 24
                width: 25
                height: 25
                text: qsTr("-")
                font.pointSize: 12
                font.bold: true
                display: AbstractButton.TextOnly
                flat: true

                Connections {
                    target: btnSubCount
                    function onClicked() {
                        if (sldCount.slide_count < 2) {
                            sldCount.slide_count = 10
                            sldCount.value = sldCount.slide_count
                        } else {
                            sldCount.slide_count -= 1
                            sldCount.value = sldCount.slide_count
                        }
                    }
                }
            }

            TextField {
                id: txtCount
                x: 281
                y: 19
                width: 50
                height: 36
                text: sldCount.slide_count
                font.pixelSize: 12
                horizontalAlignment: Text.AlignHCenter
                readOnly: true
                persistentSelection: false
                inputMask: "00"
                maximumLength: 2
                font.family: "Arial"
                placeholderText: qsTr("Text Field")

                background: Rectangle {
                    id: txtCountBg
                    color: "#eee7f8"
                    radius: 5
                    border.color: txtCount.activeFocus ? "#040316" : "#1a040316"
                    border.width: 1
                }
            }

            Label {
                id: lblTopic
                x: 8
                y: 145
                color: "#040316"
                text: qsTr("Topic is about:")
            }

            TextField {
                id: txtTopic
                x: 8
                y: 167
                width: rectangle2.width - 16
                height: 100
                color: "#040316"
                text: txtTopic.str_topic
                horizontalAlignment: Text.AlignLeft
                verticalAlignment: Text.AlignTop
                wrapMode: Text.Wrap
                padding: 5
                rightPadding: 5
                maximumLength: 270
                topPadding: 5
                leftPadding: 5
                property string str_topic: ""
                selectedTextColor: "#040316"
                selectionColor: "#66040316"
                placeholderTextColor: "#66040316"
                placeholderText: qsTr("e.g : Topic is about Data Analytics and its Significance...")

                background: Rectangle {
                    id: txtTopicBg
                    color: "#eee7f8"
                    radius: 5
                    border.color: txtTopic.activeFocus ? "#040316" : "#1a040316"
                    border.width: 1
                    focus: false
                    transformOrigin: Item.Center
                    z: -1
                }

                Connections {
                    target: txtTopic
                    function onTextEdited() {
                        txtTopic.str_topic = txtTopic.text
                        controller.SetTopic(txtTopic.str_topic)
                    }
                }
            }

            Button {
                id: button
                x: 133
                y: 273
                width: 113
                height: 32
                text: qsTr("Generate PPT")
                highlighted: false
                background: Rectangle {
                    color: button.down ? "#443dff" : "#2f27ce"
                    radius: 5
                }

                Connections {
                    target: button
                    function onClicked() { controller.GeneratePPTAsync() }
                }
            }
        }
    }
}
