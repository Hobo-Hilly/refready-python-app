from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.app import MDApp
import json
import os


class HomeScreen(Screen):
    pass


class CrewScreen(Screen):
    pass


class DutiesScreen(Screen):
    def on_enter(self):
        app = MDApp.get_running_app()
        role = app.current_role
        data = app.data.get(role, {})  # safely get role data or empty dict

        # Update the title
        self.ids.title.text = f"{role.title()} - {app.current_crew} Crew"

        # IMPORTANT: CLEAR FIRST, then set new text
        # This prevents old content from staying behind or overlapping
        self.ids.primary.text = ""                           # ← clear
        self.ids.primary.text = "\n".join([f"• {item}" for item in data.get("primary", [])])

        self.ids.secondary.text = ""                         # ← clear
        self.ids.secondary.text = "\n".join([f"• {item}" for item in data.get("secondary", [])])

        self.ids.other.text = ""                             # ← clear (or whatever your third label id is)
        self.ids.other.text = "\n".join([f"• {item}" for item in data.get("other", [])])

        # Diagram handling (unchanged from your version)
        diagram_path = f"assets/{role}_{app.current_crew.lower().replace('-', '')}_diagram.png"
        if os.path.exists(diagram_path):
            self.ids.diagram.source = diagram_path
        else:
            self.ids.diagram.source = ""  # or set a fallback image if you have one


class MechanicsScreen(Screen):
    pass


class CoverageScreen(Screen):
    pass


class SignalsScreen(Screen):
    pass


class TechFoulsScreen(Screen):
    pass


class RefReadyApp(MDApp):
    current_role = "lead"
    current_crew = "2-person"

    def build(self):
        self.theme_cls.primary_palette = "BlueGray"
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.material_style = "M3"

        # Load data
        data_path = "data/basketball.json"
        if os.path.exists(data_path):
            with open(data_path, encoding="utf-8") as f:
                self.data = json.load(f)
        else:
            self.data = {}

        # Load KV files
        for kv_file in [
            "screens/home.kv",
            "screens/crew.kv",
            "screens/duties.kv",
            "screens/mechanics.kv",
            "screens/coverage.kv",
            "screens/signals.kv",
            "screens/techfouls.kv",
        ]:
            if os.path.exists(kv_file):
                Builder.load_file(kv_file)

        sm = ScreenManager()
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(CrewScreen(name="crew"))
        sm.add_widget(DutiesScreen(name="duties"))
        sm.add_widget(MechanicsScreen(name="mechanics"))
        sm.add_widget(CoverageScreen(name="coverage"))
        sm.add_widget(SignalsScreen(name="signals"))
        sm.add_widget(TechFoulsScreen(name="techfouls"))

        return sm

    def set_crew(self, crew_size):
        self.current_crew = crew_size
        self.root.current = "crew"

    def set_role(self, role):
        self.current_role = role
        self.root.current = "duties"

    def go_home(self):
        self.root.current = "home"


if __name__ == "__main__":
    RefReadyApp().run()