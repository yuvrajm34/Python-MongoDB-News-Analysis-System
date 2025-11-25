import frontend.screen as scr
from phase2_backend.recentArticles import recentArticles


class RecentArticlesScreen(scr.Screen):
    def __init__(self, db, main_menu_screen):
        super().__init__()
        self.db = db
        self.main_menu_screen = main_menu_screen
        self.next_screen = main_menu_screen

    def _get_header_str(self):
        return "Recent Articles By Source"

    def setup(self):
        self.next_screen = self.main_menu_screen

    def user_actions(self):
        print(self._get_header_str())

        invalid = ["{","}","[","]","|","(",")","+","*","-","?"]
        # flag = 0

        # while True:
        #     flag = 0
        source = input("Input a source name or press Enter to return: ").strip()

        for character in invalid:
            if character in source:
                source = source.replace(character,f"\\{character}")

        print("Modified: " + source)
            # for character in invalid:
            #     if character in source: 
            #         print(f"Invalid Character: {character}")
            #         flag = 1
            #         break
            # if(not flag):
            #     break

        if source == "":
            self.next_screen = self.main_menu_screen
            return

        try:
            results = recentArticles(source.lower(),self.db)
        except ValueError as exc:
            print(exc)
            self.next_screen = self
            return

        if not results:
            print("No articles found.")
        else:
            self._set_list(results, ["title", "published"], ["Title", "Date Published"])
            self._write_list()

        input("\nPress Enter to return to the main menu...")
        self.next_screen = self.main_menu_screen

    def get_next_screen(self):
        return self.next_screen