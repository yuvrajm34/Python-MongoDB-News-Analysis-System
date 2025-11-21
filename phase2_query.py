import sys
import pymongo
import frontend.screen as scr
from frontend.common_words_screen import CommonWordsScreen


def build_main_menu(db):
    main_menu = scr.MainMenuScreen()
    common_words_screen = CommonWordsScreen(db, main_menu)

    main_menu.set_options([
        scr.Screen.Option("See most common words", "1", common_words_screen),
        scr.Screen.Option("See article differences between news and blogs", "2", None),
        scr.Screen.Option("See top 5 news sources in 2015", "3", None),
        scr.Screen.Option("See 5 most recent articles by sources", "4", None),
        scr.Screen.Option("Quit", "q", None),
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

    while curr_screen is not None:
        if prev_screen != curr_screen:
            curr_screen.setup()
        curr_screen.user_actions()
        

        prev_screen = curr_screen
        next_screen = curr_screen.get_next_screen()
        if next_screen is None:
            if curr_screen.user_input.lower() == "q":
                break

            print("\nThat option is not available yet. Returning to the main menu...\n")
            curr_screen = main_menu
            continue

        curr_screen = next_screen

    client.close()
    
if __name__ == "__main__":
    main()