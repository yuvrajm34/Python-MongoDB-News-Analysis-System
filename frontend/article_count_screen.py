import frontend.screen as scr
import phase2_backend.articlesDiff as a_diff

class ArticleCountScreen(scr.Screen):
    
    def __init__(self, db, main_menu_screen):
        super().__init__()
        self.days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        
        # Set db and main menu screen
        self.db = db
        self.main_menu_screen = main_menu_screen
    
    def _get_header_str(self):
        return "Get Article Count Difference"
    
    '''
    Get user input for the date.
    Return None if there is an error, otherwise return the user inputted date
    '''
    def _get_user_date(self, msg):
        user_in = input(msg)
        split_str = user_in.split("-")
        
        # Check length of split_str
        if len(split_str) != 3:
            return None
        
        year = split_str[0]
        month = split_str[1]
        day = split_str[2]
        # Check length of individual parts of split_str
        if len(year) != 4 or len(month) != 2 or len(day) != 2:
            return None
        
        # Make sure each input is a positive number
        if not (year.isdigit() and month.isdigit() and day.isdigit()):
            return None
        
        year = int(year)
        month = int(month)
        day = int(day)
        # Make sure each value is valid
        if not (month > 0 and month <= 12 and day > 0 and day <= self.days_in_month[month - 1]):
            return None
        
        return user_in
    
    def user_actions(self):
        # Get user input
        date = self._get_user_date("Enter article date in the format YYYY-MM-DD: ")
        while date == None:
            date = self._get_user_date("Invalid date entry, enter article date in the format YYYY-MM-DD: ")
            
        data = a_diff.articlesDiff(self.db, date)
        print(f"\nInformation about {date}:")
        
        # Print information
        news_total = data["news_count"]
        blog_total = data["blog_count"]
        if news_total == 0 and blog_total == 0:
            print(f"{data['message']}")
        else:
            print(f"Number of news articles: {news_total}")
            print(f"Number of blog articles: {blog_total}")
            if data['leading_type'] == "news":
                print(f"There are {data['difference']} more news articles than blog articles.")
            elif data['leading_type'] == "blog":
                print(f"There are {data['difference']} more blog articles than news articles.")
            elif data['leading_type'] == "tie":
                print("There are an equal amount of news and blog articles.")
        
        input("\nPress Enter to go to main menu.")
    
    def get_next_screen(self):
        return self.main_menu_screen