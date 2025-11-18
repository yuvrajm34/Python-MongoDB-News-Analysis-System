import frontend.screen as scr

def main():
    MAIN_MENU_SCREEN = scr.MainMenuScreen()
    
    MAIN_MENU_SCREEN.set_options([scr.Screen.Option("See most common words", "1", None), scr.Screen.Option("See article differences between news and blogs", "2", None), scr.Screen.Option("See top 5 news sources in 2015", "3", None), scr.Screen.Option("See 5 most recent articles by sources", "4", None)])
    
    curr_screen: scr.Screen = MAIN_MENU_SCREEN
    prev_screen: scr.Screen = None
    
    while curr_screen != None:
        if prev_screen != curr_screen:
            curr_screen.setup()
        curr_screen.user_actions()
        
        prev_screen = curr_screen
        curr_screen = curr_screen.get_next_screen()
        

if __name__ == "__main__":
    main()