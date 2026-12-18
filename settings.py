#!/usr/bin/env python3

import shutil
import sys

from pathlib import Path

from PyQt6.QtCore import (
    QLibraryInfo,
    QLocale,
    QProcess,
    QSize,
    Qt,
    QTranslator,
)

from PyQt6.QtGui import QIcon

from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QStyle,
    QToolButton,
    QVBoxLayout,
    QWidget,
)


# ============================================================
# Configuration
# ============================================================

APP_NAME = "Qutaq Settings"
APP_VERSION = "0.1.0"
APP_ID = "qutaq-settings"

COLUMNS = 4
ICON_SIZE = 48
BUTTON_HEIGHT = 110


# ============================================================
# Translations
# ============================================================

def install_translations(app):
    locale = QLocale.system()
    translators = []

    qt_translator = QTranslator(app)

    qt_path = QLibraryInfo.path(
        QLibraryInfo.LibraryPath.TranslationsPath
    )

    if qt_translator.load(
        locale,
        "qtbase",
        "_",
        qt_path
    ):
        app.installTranslator(qt_translator)
        translators.append(qt_translator)

    translator = QTranslator(app)

    directories = [
        Path(__file__).resolve().parent
        / "translations",

        Path(sys.prefix)
        / "share/qutaq-settings/translations",

        Path(
            "/usr/local/share/qutaq-settings/translations"
        ),

        Path(
            "/usr/share/qutaq-settings/translations"
        ),
    ]

    for directory in directories:
        if translator.load(
            locale,
            "settings",
            "_",
            str(directory)
        ):
            app.installTranslator(translator)
            translators.append(translator)
            break

    return translators


# ============================================================
# Icons
# ============================================================

def get_icon(names, fallback):
    for name in names:
        icon = QIcon.fromTheme(name)

        if not icon.isNull():
            return icon

    return QApplication.style().standardIcon(
        fallback
    )


# ============================================================
# Main window
# ============================================================

class SettingsWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            self.tr("System Settings")
        )

        self.setWindowFlags(
            Qt.WindowType.Window
            | Qt.WindowType.CustomizeWindowHint
            | Qt.WindowType.WindowTitleHint
            | Qt.WindowType.WindowCloseButtonHint
        )

        self.setWindowFlag(
            Qt.WindowType.WindowMinimizeButtonHint,
            False
        )

        self.setWindowFlag(
            Qt.WindowType.WindowMaximizeButtonHint,
            False
        )

        self.setMinimumSize(640, 360)
        self.resize(720, 600)

        self.init_ui()

    # --------------------------------------------------------
    # Settings applications
    # --------------------------------------------------------

    def get_categories(self):
        return [
            {
                "title": self.tr("Personal"),

                "items": [
                    {
                        "name": self.tr("Desktop"),

                        "description": self.tr(
                            "Configure desktop wallpaper "
                            "and icons"
                        ),

                        "command": [
                            "pcmanfm-qt",
                            "--desktop-pref=general",
                        ],

                        "icons": [
                            "preferences-desktop-wallpaper",
                            "preferences-desktop",
                            "user-desktop",
                        ],
                    },

                    {
                        "name": self.tr("Workspaces"),

                        "description": self.tr(
                            "Configure virtual desktops"
                        ),

                        "command": [
                            "qutaq-workspaces",
                        ],

                        "icons": [
                            "preferences-desktop-virtual-desktops",
                            "preferences-desktop-workspaces",
                            "user-desktop",
                        ],
                    },

                    {
                        "name": self.tr("Shortcuts"),

                        "description": self.tr(
                            "Configure global keyboard shortcuts"
                        ),

                        "command": [
                            "qutaq-shortcuts",
                        ],

                        "icons": [
                            "preferences-desktop-keyboard-shortcuts",
                            "input-keyboard",
                        ],
                    },

                    {
                        "name": self.tr(
                            "Startup Applications"
                        ),

                        "description": self.tr(
                            "Configure startup applications"
                        ),

                        "command": [
                            "qutaq-autostart",
                        ],

                        "icons": [
                            "preferences-system-session",
                            "system-run",
                        ],
                    },
                ],
            },

            {
                "title": self.tr("Hardware"),

                "items": [
                    {
                        "name": self.tr("Keyboard"),

                        "description": self.tr(
                            "Configure keyboard settings "
                            "and layouts"
                        ),

                        "command": [
                            "qutaq-keyboard",
                        ],

                        "icons": [
                            "preferences-desktop-keyboard",
                            "input-keyboard",
                        ],
                    },

                    {
                        "name": self.tr(
                            "Mouse and Touchpad"
                        ),

                        "description": self.tr(
                            "Configure mouse and touchpad settings"
                        ),

                        "command": [
                            "qutaq-mouse",
                        ],

                        "icons": [
                            "preferences-desktop-mouse",
                            "input-mouse",
                        ],
                    },

                    {
                        "name": self.tr("Display"),

                        "description": self.tr(
                            "Configure displays, resolution "
                            "and scaling"
                        ),

                        "command": [
                            "qutaq-display",
                        ],

                        "icons": [
                            "preferences-desktop-display",
                            "video-display",
                        ],
                    },

                    {
                        "name": self.tr("Sound"),

                        "description": self.tr(
                            "Configure audio devices and volume"
                        ),

                        "command": [
                            "pavucontrol-qt",
                        ],

                        "icons": [
                            "preferences-desktop-sound",
                            "multimedia-volume-control",
                            "audio-card",
                        ],
                    },

                    {
                        "name": self.tr("Power"),

                        "description": self.tr(
                            "Configure power management"
                        ),

                        "command": [
                            "qutaq-power",
                        ],

                        "icons": [
                            "preferences-system-power-management",
                            "battery",
                        ],
                    },

                    {
                        "name": self.tr("Bluetooth"),

                        "description": self.tr(
                            "Manage Bluetooth devices"
                        ),

                        "command": [
                            "blueman-manager",
                        ],

                        "icons": [
                            "preferences-system-bluetooth",
                            "bluetooth",
                        ],
                    },

                    {
                        "name": self.tr("Network"),

                        "description": self.tr(
                            "Configure network connections"
                        ),

                        "command": [
                            "nm-connection-editor",
                        ],

                        "icons": [
                            "preferences-system-network",
                            "network-wired",
                            "network-wireless",
                        ],
                    },
                ],
            },

            {
                "title": self.tr("System"),

                "items": [
                    {
                        "name": self.tr(
                            "Default Applications"
                        ),

                        "description": self.tr(
                            "Configure default applications"
                        ),

                        "command": [
                            "qutaq-defaultapps",
                        ],

                        "icons": [
                            "preferences-desktop-default-applications",
                            "preferences-desktop",
                        ],
                    },

                    {
                        "name": self.tr(
                            "System Information"
                        ),

                        "description": self.tr(
                            "View system information"
                        ),

                        "command": [
                            "qutaq-about",
                        ],

                        "icons": [
                            "preferences-system-information",
                            "computer",
                            "help-about",
                        ],
                    },
                ],
            },
        ]

    # --------------------------------------------------------
    # Main interface
    # --------------------------------------------------------

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            14, 14, 14, 14
        )

        main_layout.setSpacing(12)

        # Scrollable settings page.

        scroll_area = QScrollArea()

        scroll_area.setWidgetResizable(True)

        scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        content = QWidget()

        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(
            4, 4, 4, 4
        )

        content_layout.setSpacing(16)

        categories = self.get_categories()

        visible_categories = []

        # Hide unavailable applications.

        for category in categories:
            available_items = [
                item
                for item in category["items"]
                if shutil.which(
                    item["command"][0]
                ) is not None
            ]

            # Hide empty categories.

            if available_items:
                visible_categories.append(
                    {
                        "title": category["title"],
                        "items": available_items,
                    }
                )

        # Create settings categories.

        for index, category in enumerate(
            visible_categories
        ):
            if index > 0:
                content_layout.addWidget(
                    self.create_separator()
                )

            section = self.create_section(
                category["title"],
                category["items"]
            )

            content_layout.addWidget(section)

        # Empty state.

        if not visible_categories:
            empty_label = QLabel(
                self.tr(
                    "No settings applications found."
                )
            )

            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            empty_label.setWordWrap(True)

            content_layout.addWidget(
                empty_label
            )

        content_layout.addStretch()

        scroll_area.setWidget(content)

        main_layout.addWidget(
            scroll_area,
            1
        )

        # Bottom separator.

        main_layout.addWidget(
            self.create_separator()
        )

        # Close button.

        bottom_layout = QHBoxLayout()

        bottom_layout.addStretch()

        close_button = QPushButton(
            self.tr("Close")
        )

        close_button.clicked.connect(
            self.close
        )

        bottom_layout.addWidget(
            close_button
        )

        main_layout.addLayout(
            bottom_layout
        )

    # --------------------------------------------------------
    # Separator
    # --------------------------------------------------------

    def create_separator(self):
        separator = QFrame()

        separator.setFrameShape(
            QFrame.Shape.HLine
        )

        separator.setFrameShadow(
            QFrame.Shadow.Sunken
        )

        return separator

    # --------------------------------------------------------
    # Settings category
    # --------------------------------------------------------

    def create_section(self, title, items):
        widget = QWidget()

        layout = QVBoxLayout(widget)

        layout.setContentsMargins(
            0, 0, 0, 0
        )

        layout.setSpacing(10)

        title_label = QLabel(title)

        font = title_label.font()

        font.setBold(True)

        title_label.setFont(font)

        layout.addWidget(
            title_label
        )

        grid = QGridLayout()

        grid.setHorizontalSpacing(8)
        grid.setVerticalSpacing(8)

        for column in range(COLUMNS):
            grid.setColumnStretch(
                column,
                1
            )

        for index, item in enumerate(items):
            row = index // COLUMNS
            column = index % COLUMNS

            launcher = self.create_launcher(
                item
            )

            grid.addWidget(
                launcher,
                row,
                column
            )

        layout.addLayout(grid)

        return widget

    # --------------------------------------------------------
    # Application launcher
    # --------------------------------------------------------

    def create_launcher(self, item):
        button = QToolButton()

        button.setText(
            item["name"]
        )

        button.setToolTip(
            item["description"]
        )

        button.setAccessibleName(
            item["name"]
        )

        button.setAccessibleDescription(
            item["description"]
        )

        icon = get_icon(
            item["icons"],
            QStyle.StandardPixmap.SP_ComputerIcon
        )

        button.setIcon(icon)

        button.setIconSize(
            QSize(
                ICON_SIZE,
                ICON_SIZE
            )
        )

        button.setToolButtonStyle(
            Qt.ToolButtonStyle.ToolButtonTextUnderIcon
        )

        button.setAutoRaise(True)

        button.setMinimumHeight(
            BUTTON_HEIGHT
        )

        button.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        command = item["command"]

        button.clicked.connect(
            lambda checked=False, cmd=command:
            self.launch_application(cmd)
        )

        return button

    # --------------------------------------------------------
    # Launch application
    # --------------------------------------------------------

    def launch_application(self, command):
        if not command:
            return

        executable = shutil.which(
            command[0]
        )

        if executable is None:
            QMessageBox.warning(
                self,
                self.tr("Application Error"),
                self.tr(
                    "Application not found: {command}"
                ).format(
                    command=command[0]
                )
            )

            return

        arguments = command[1:]

        try:
            success, pid = QProcess.startDetached(
                executable,
                arguments
            )

            if not success:
                QMessageBox.critical(
                    self,
                    self.tr("Application Error"),
                    self.tr(
                        "Failed to launch application: "
                        "{command}"
                    ).format(
                        command=command[0]
                    )
                )

        except Exception as error:
            QMessageBox.critical(
                self,
                self.tr("Application Error"),
                self.tr(
                    "Failed to launch application:\n"
                    "{error}"
                ).format(
                    error=str(error)
                )
            )

    # --------------------------------------------------------
    # Escape key
    # --------------------------------------------------------

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
            return

        super().keyPressEvent(event)


# ============================================================
# Main
# ============================================================

def main():
    app = QApplication(sys.argv)

    app.setApplicationName(
        APP_NAME
    )

    app.setApplicationVersion(
        APP_VERSION
    )

    app.setDesktopFileName(
        APP_ID
    )

    translators = install_translations(app)

    icon = get_icon(
        [
            "preferences-system",
            "preferences-desktop",
            "settings",
        ],

        QStyle.StandardPixmap.SP_FileDialogDetailedView
    )

    app.setWindowIcon(icon)

    window = SettingsWindow()

    window.setWindowIcon(icon)

    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())