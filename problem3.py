import sys
import re
import maya.cmds as cmds
import maya.OpenMayaUI as omui
from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

def Maya_main_window():
    main_window_ptr = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_window_ptr), QtWidgets.QMainWindow)

class MyWindow(QtWidgets.QMainWindow):
    #the window
    def __init__(self, parent=Maya_main_window()):
        super(MyWindow, self).__init__(parent)
        self.setWindowTitle("Maya object manager")
        self.resize(400, 300)

        self.create_central_widget()
        self.create_layout()
        self.create_connections()

#layout creation and stuff
    def create_central_widget(self):
       #labels & names
       self.name_label = QtWidgets.QLabel("Name:")
       self.name_input = QtWidgets.QLineEdit()
       self.name_input.setPlaceholderText("e.g. props, John Doe")

       #Buttons
       self.group_button = QtWidgets.QPushButton("Group")
       self.select_button = QtWidgets.QPushButton("Select")
       self.ungroup_button = QtWidgets.QPushButton("Ungroup")
       #Extra cred(remane) + a delete button for fun and practice
       self.rename_button = QtWidgets.QPushButton("Rename")
       self.delete_button = QtWidgets.QPushButton("Delete")

    def create_layout(self):
      central_widget = QtWidgets.QWidget(self)
      self.setCentralWidget(central_widget)

    
      main_layout = QtWidgets.QVBoxLayout(central_widget)

      imput_layout = QtWidgets.QHBoxLayout()
      imput_layout.addWidget(self.name_label)
      imput_layout.addWidget(self.name_input)

      main_layout.addLayout(imput_layout)
      main_layout.addWidget(self.group_button)
      main_layout.addWidget(self.select_button)
      main_layout.addWidget(self.ungroup_button)
      main_layout.addWidget(self.rename_button)
      main_layout.addWidget(self.delete_button)

    #indention was wrong here if this fixes things i'll be mad
    def create_connections(self):
          self.group_button.clicked.connect(self.group_objects)
          self.select_button.clicked.connect(self.select_objects)
          self.ungroup_button.clicked.connect(self.ungroup_objects)
          self.rename_button.clicked.connect(self.rename_objects)
          self.delete_button.clicked.connect(self.delete_objects)

    def get_valid_objects(self):
        name = self.name_input.text()

        #making sure the name is not empty
        if not name:
            QtWidgets.QMessageBox.critical(self, "Error", "Please enter a name/groupname.")
            return None

        if not re.match(r"^[a-zA-Z0-9_]+$", name):
            QtWidgets.QMessageBox.critical(self, "Error", "Name/groupname can only contain letters, numbers, and underscores.")
            return None
        
        return name

    #Button time (button functions)

    # Grouping objects
    def group_objects(self):
        group_name = self.get_valid_objects()
        if not group_name:
            return

        # Maya command to get selected objects
        self.select_button = cmds.ls(selection=True)
        if not self.select_button:
            QtWidgets.QMessageBox.critical(self, "Error", "Please select objects to group.")
            return

        cmds.group(self.select_button, name=group_name)

        create_group = cmds.group(self.select_button, name=group_name)
        print(f"Created group: {create_group}")

    # Selecting object groups
    def select_objects(self):
        group_name = self.get_valid_objects()
        if not group_name:
            return

        if not cmds.objExists(group_name):
            cmds.error(f"Group '{group_name}' does not exist in the scene.")
            return

        cmds.select(group_name, replace=True)
        print(f"Selected group: {group_name}")

    # Ungrouping object groups
    def ungroup_objects(self):
        group_name = self.get_valid_objects()
        if not group_name:
            return

        if not cmds.objExists(group_name):
            cmds.error(f"Group '{group_name}' does not exist in the scene.")
            return

        cmds.ungroup(group_name)
        print(f"Ungrouped group: {group_name}")

    # Renaming object groups
    def rename_objects(self):
        group_name = self.get_valid_objects()
        if not group_name:
            return

        if not cmds.objExists(group_name):
            cmds.error(f"Group '{group_name}' does not exist in the scene.")
            return

        new_name = self.name_input.text()
        if not new_name:
            QtWidgets.QMessageBox.critical(self, "Error", "Please enter a new name for the group.")
            return

        if not re.match(r"^[a-zA-Z0-9_]+$", new_name):
            QtWidgets.QMessageBox.critical(self, "Error", "New name can only contain letters, numbers, and underscores.")
            return

        cmds.rename(group_name, new_name)
        print(f"Renamed group from '{group_name}' to '{new_name}'")

    # Deleting object groups
    def delete_objects(self):
        group_name = self.get_valid_objects()
        if not group_name:
            return

        if not cmds.objExists(group_name):
            cmds.error(f"Group '{group_name}' does not exist in the scene.")
            return

        cmds.delete(group_name)
        print(f"Deleted group: {group_name}")

# Opening the Maya main window
if __name__ == "__main__":
    app = QtWidgets.QApplication.instance()
    if not app:
        app = QtWidgets.QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())
