import frontend.screen as scr

def main():
    curr_screen: scr.Screen = None
    prev_screen: scr.Screen = None
    
    while curr_screen != None:
        if prev_screen != curr_screen:
            curr_screen.setup()
        curr_screen.user_actions()
        
        prev_screen = curr_screen
        curr_screen = curr_screen.get_next_screen()
        

if __name__ == "__main__":
    main()