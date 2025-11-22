import frontend.screen as scr
from phase2_backend.topSources import topSources


class TopSourcesScreen(scr.Screen):
    def __init__(self, db, main_menu_screen):
        super().__init__()
        self.db = db
        self.main_menu_screen = main_menu_screen
        self.next_screen = main_menu_screen

    def _get_header_str(self):
        return "Top sources from 2015"

    def setup(self):
        self.next_screen = self.main_menu_screen

    def user_actions(self):
        print(self._get_header_str())
        # interaction = input("Press Enter to return: ").strip()

        # if interaction == "":
        #     self.next_screen = self.main_menu_screen
        #     return

        try:
            results = topSources(self.db)
        except ValueError as exc:
            print(exc)
            self.next_screen = self
            return

        if not results:
            print("No sources found.")
        else:
            self._set_list(results, ["source", "articles_published"], ["Source", "Articles Published"])
            self._write_list()

        input("\nPress Enter to return to the main menu...")
        self.next_screen = self.main_menu_screen

    def get_next_screen(self):
        return self.next_screen