import os
import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from controller.Controller import Controller

from autogen.settings import url, import_paths

import os
os.environ["QT_QUICK_CONTROLS_STYLE"] = "Imagine"

if __name__ == '__main__':
    try:
        app = QGuiApplication(sys.argv)
        engine = QQmlApplicationEngine()

        # Use sys._MEIPASS when bundled by PyInstaller
        if getattr(sys, 'frozen', False):
            app_dir = Path(sys._MEIPASS)
        else:
            app_dir = Path(__file__).parent.parent

        # Add QML import paths relative to app_dir
        engine.addImportPath(os.fspath(app_dir))
        for path in import_paths:
            engine.addImportPath(os.fspath(app_dir / path))

        qml_path = app_dir / url
        print(f"Loading QML from: {qml_path}")

        controller = Controller()
        engine.rootContext().setContextProperty("controller", controller)

        engine.load(os.fspath(qml_path))

        if not engine.rootObjects():
            print("Failed to load root objects.")
            sys.exit(-1)

        sys.exit(app.exec())

    except Exception as e:
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
