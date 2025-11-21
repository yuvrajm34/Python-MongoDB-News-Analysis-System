import frontend.screen as scr
from common_words_query import most_common_words_by_media_type


class CommonWordsScreen(scr.Screen):
    def __init__(self, db, main_menu_screen):
        super().__init__()
        self.db = db
        self.main_menu_screen = main_menu_screen
        self.next_screen = main_menu_screen

    def _get_header_str(self):
        return "Most common words by media type"

    def setup(self):
        self.next_screen = self.main_menu_screen

    def user_actions(self):
        print("=============================================================================")
        print(self._get_header_str())
        media_type = input("Enter media type (news/blog) or press Enter to return: ").strip()

        if media_type == "":
            self.next_screen = self.main_menu_screen
            return

        try:
            results = most_common_words_by_media_type(self.db, media_type)
        except ValueError as exc:
            print(exc)
            self.next_screen = self
            return

        if not results:
            print("No articles found for that media type.")
        else:
            self._set_list(results, ["word", "count"], ["Word", "Count"])
            self._write_list()

        input("\nPress Enter to return to the main menu...")
        self.next_screen = self.main_menu_screen

    def get_next_screen(self):
        return self.next_screen