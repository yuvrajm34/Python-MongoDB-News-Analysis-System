import sys
import pymongo
import frontend.screen as scr
from frontend.common_words_screen import CommonWordsScreen
from frontend.recent_articles_screen import RecentArticlesScreen
from frontend.top_sources_screen import TopSourcesScreen

def build_main_menu(db):
    main_menu = scr.MainMenuScreen()
    common_words_screen = CommonWordsScreen(db, main_menu)
    top_sources_screen = TopSourcesScreen(db, main_menu)
    recent_articles_screen = RecentArticlesScreen(db, main_menu)

    main_menu.set_options([
        scr.Screen.Option("See most common words", "1", common_words_screen),
        scr.Screen.Option("See article differences between news and blogs", "2", None),
        scr.Screen.Option("See top 5 news sources in 2015", "3", top_sources_screen),
        scr.Screen.Option("See 5 most recent articles by sources", "4", recent_articles_screen),
        scr.Screen.Option("Exit program", "q", None),
    ])

    return main_menu


def main():
    
    # Make sure the command line arguments is correct
    if len(sys.argv) < 2:
        print("Usage: python phase2_query.py <mongo_port>")
        return

    # Make sure the port number is an integer
    try:
        mongo_port = int(sys.argv[1])
    except ValueError:
        print("Port must be an integer value.")
        return

    # Load db
    client = pymongo.MongoClient("localhost", mongo_port)
    db = client["291db"]

    main_menu: scr.Screen = build_main_menu(db)
    curr_screen: scr.Screen = main_menu
    prev_screen: scr.Screen | None = None

    # Please do NOT modify
    while curr_screen is not None:
        if prev_screen != curr_screen:
            curr_screen.setup()
            curr_screen.print_separator()
        curr_screen.user_actions()
        
        prev_screen = curr_screen
        next_screen = curr_screen.get_next_screen()
        curr_screen = next_screen

    client.close()
    
if __name__ == "__main__":
    main()