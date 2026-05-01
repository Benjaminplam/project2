from PyQt6.QtWidgets import *
from gui import *
from data_all import *


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)



        # List of all state users can choose from.
        self.statebox.addItems(["Select a State",
        "Alabama", "Alaska", "Arizona", "Arkansas", "California",
        "Colorado", "Connecticut", "Delaware", "Florida", "Georgia",
        "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa",
        "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland",
        "Massachusetts", "Michigan", "Minnesota", "Mississippi", "Missouri",
        "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey",
        "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio",
        "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island", "South Carolina",
        "South Dakota", "Tennessee", "Texas", "Utah", "Vermont",
        "Virginia", "Washington", "West Virginia", "Wisconsin", "Wyoming"])



# Connections for both pushButtons.
        self.pushButton_common_disaster.clicked.connect(self.common_disasters)
        self.pushButton_risk_ranker.clicked.connect(self.risk_ranker)


# First of two Main functions, function will give users a
# description of the must common Natural disaster in their chosen state ####
# Function accounts for invalid data if user doesn't select state in dropdown menu.
    def common_disasters(self):
        state = self.statebox.currentText()


        if state == "Select a State":
            self.label_invalid_state.setText("Select a State")
            self.label_invalid_common.setText("Choose a State")
            self.text_main.setText("N/A")
            return

        self.label_invalid_common.setText("")
        self.label_invalid_risk.setText("")
        self.label_invalid_state.setText("")

        description = common_disasters[state]
        self.text_main.setText(f'Most Common Disaster in {state}\n\n'
        f'{description}')


# Second of Main functions, function lists commonly occurring natural disasters#
# Disasters are ranked by a star system from most likely to least likely



    def risk_ranker(self):
        state = self.statebox.currentText()


        if state == "Select a State":
            self.label_invalid_state.setText("Select a State")
            self.label_invalid_risk.setText("Choose a State")
            self.text_main.setText("N/A")
            return

        self.label_invalid_risk.setText("")
        self.label_invalid_common.setText("")
        self.label_invalid_state.setText("")

        icons = risk_ranker_data[state]
        total_score = sum(weather for icon_name, weather in icons)

        output = f'Total Risk Ranker Score of {total_score}/25 \n\n'
        output += f'Top 5 Risk of Natural Disaster {state}\n\n'


        for icon_name, weather in icons:
            output += f'{star_system(weather)}  {icon_name}\n'

        self.text_main.setText(output)

