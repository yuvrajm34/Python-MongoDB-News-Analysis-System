import frontend.screen as scr

class ArticleCountScreen(scr.Screen):
    
    def __init__(self, db, main_menu_screen):
        super().__init__()
        
        # Set db and main menu screen
        self.db = db
        self.main_menu_screen = main_menu_screen
    
    def _get_header_str(self):
        return "Get Article Count Difference"
    
    def user_actions(self):
        input("Press Enter to go to main menu.")
    
    def get_next_screen(self):
        return self.main_menu_screen