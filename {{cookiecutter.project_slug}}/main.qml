import QtCore
import QtQuick.Controls
import QtQuick.Dialogs
import QtQuick.Layouts

ApplicationWindow {
    id: root
    width: 1024
    height: 720
    minimumWidth: 800
    minimumHeight: 600
    visible: true
    title: "{{ cookiecutter.project_name }}"

    property string contentText: "Welcome to your PySide6 application!"
    property string statusText: "Ready"
    property bool toolbarVisible: true
    property bool statusbarVisible: true

    function updateContent(text) {
        contentText = text
        statusText = text
        statusResetTimer.restart()
    }

    Timer {
        id: statusResetTimer
        interval: 2000
        running: false
        repeat: false
        onTriggered: statusText = "Ready"
    }

    FileDialog {
        id: openFileDialog
        title: "Open File"
        nameFilters: ["All Files (*)", "Text Files (*.txt)", "Python Files (*.py)"]
        onAccepted: {
            const path = String(selectedFile)
            const fileName = path.split("/").pop()
            root.updateContent("Opened: " + fileName)
        }
    }

    Dialog {
        id: aboutDialog
        title: "About {{ cookiecutter.project_name }}"
        modal: true
        standardButtons: Dialog.Ok
        contentItem: Label {
            text: "{{ cookiecutter.project_name }}\n{{ cookiecutter.project_short_description }}\nVersion: " + Qt.application.version + "\nAuthor: {{ cookiecutter.author_name }}"
            wrapMode: Text.WordWrap
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
            padding: 12
        }
    }

    Action {
        id: newAction
        text: "&New"
        shortcut: StandardKey.New
        onTriggered: root.updateContent("New action triggered")
    }

    Action {
        id: openAction
        text: "&Open..."
        shortcut: StandardKey.Open
        onTriggered: openFileDialog.open()
    }

    Action {
        id: saveAction
        text: "&Save"
        shortcut: StandardKey.Save
        onTriggered: root.updateContent("Save action triggered")
    }

    Action {
        id: quitAction
        text: "&Quit"
        shortcut: StandardKey.Quit
        onTriggered: Qt.quit()
    }

    Action {
        id: cutAction
        text: "Cu&t"
        shortcut: StandardKey.Cut
        onTriggered: root.updateContent("Cut action triggered")
    }

    Action {
        id: copyAction
        text: "&Copy"
        shortcut: StandardKey.Copy
        onTriggered: root.updateContent("Copy action triggered")
    }

    Action {
        id: pasteAction
        text: "&Paste"
        shortcut: StandardKey.Paste
        onTriggered: root.updateContent("Paste action triggered")
    }

    Action {
        id: toggleToolbarAction
        text: "&Toolbar"
        checkable: true
        checked: true
        onToggled: root.toolbarVisible = checked
    }

    Action {
        id: toggleStatusbarAction
        text: "&Status Bar"
        checkable: true
        checked: true
        onToggled: root.statusbarVisible = checked
    }

    Action {
        id: aboutAction
        text: "&About"
        onTriggered: aboutDialog.open()
    }

    menuBar: MenuBar {
        Menu {
            title: "&File"
            Action { text: newAction.text; shortcut: newAction.shortcut; onTriggered: newAction.trigger() }
            Action { text: openAction.text; shortcut: openAction.shortcut; onTriggered: openAction.trigger() }
            Action { text: saveAction.text; shortcut: saveAction.shortcut; onTriggered: saveAction.trigger() }
            MenuSeparator {}
            Action { text: quitAction.text; shortcut: quitAction.shortcut; onTriggered: quitAction.trigger() }
        }

        Menu {
            title: "&Edit"
            Action { text: cutAction.text; shortcut: cutAction.shortcut; onTriggered: cutAction.trigger() }
            Action { text: copyAction.text; shortcut: copyAction.shortcut; onTriggered: copyAction.trigger() }
            Action { text: pasteAction.text; shortcut: pasteAction.shortcut; onTriggered: pasteAction.trigger() }
        }

        Menu {
            title: "&View"
            MenuItem {
                action: toggleToolbarAction
            }
            MenuItem {
                action: toggleStatusbarAction
            }
        }

        Menu {
            title: "&Help"
            Action { text: aboutAction.text; onTriggered: aboutAction.trigger() }
        }
    }

    header: ToolBar {
        visible: root.toolbarVisible
        RowLayout {
            anchors.fill: parent
            spacing: 8
            ToolButton { action: newAction }
            ToolButton { action: openAction }
            ToolButton { action: saveAction }
            ToolSeparator {}
            ToolButton { action: cutAction }
            ToolButton { action: copyAction }
            ToolButton { action: pasteAction }
            Item { Layout.fillWidth: true }
        }
    }

    footer: ToolBar {
        visible: root.statusbarVisible
        RowLayout {
            anchors.fill: parent
            spacing: 8
            Label {
                text: root.statusText
                Layout.alignment: Qt.AlignVCenter
            }
            Item { Layout.fillWidth: true }
            Label {
                text: "Version: " + Qt.application.version
                Layout.alignment: Qt.AlignRight | Qt.AlignVCenter
            }
        }
    }

    Rectangle {
        anchors.fill: parent
        color: "#f3f5f7"

        ColumnLayout {
            anchors.fill: parent
            anchors.margins: 24
            spacing: 16

            Label {
                text: "{{ cookiecutter.project_name }}"
                font.pixelSize: 30
                font.bold: true
                Layout.alignment: Qt.AlignHCenter
            }

            Label {
                text: "{{ cookiecutter.project_short_description }}"
                color: "#5f6368"
                font.pixelSize: 14
                Layout.alignment: Qt.AlignHCenter
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.preferredHeight: 180
                radius: 8
                color: "#ffffff"
                border.color: "#d0d7de"

                Label {
                    anchors.centerIn: parent
                    text: root.contentText
                    font.pixelSize: 16
                    color: "#202124"
                }
            }

            RowLayout {
                spacing: 8
                Button {
                    text: "Action 1"
                    onClicked: root.updateContent("Button 1 clicked!")
                }
                Button {
                    text: "Action 2"
                    onClicked: root.updateContent("Button 2 clicked!")
                }
                Button {
                    text: "Action 3"
                    onClicked: root.updateContent("Button 3 clicked!")
                }
                Item { Layout.fillWidth: true }
            }

            Item { Layout.fillHeight: true }
        }
    }
}
