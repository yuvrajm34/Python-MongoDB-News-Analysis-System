'''
Screen class, which is used to control what the User is looking at
'''
class Screen:
    
    '''
    Option object, used to identify options the User can use while on that screen to go to another screen
    '''
    class Option:
        def __init__(self, display, detectChar, newScreen):
            self.display: str = display
            self.detectChar: str = detectChar
            self.newScreen: Screen = newScreen
            
    def __init__(self):
        self.options = None
        self.user_input = ""
        
        # Table stuff
        self.display_list = [] # Table to be displayed
        self.key_order = [] # The order at which the keys should be displayed
        self.display_order = [] # The headers at which the table should be displayed
        
        
    '''
    Set the next screen options
    '''
    def set_options(self, options):
        self.options = options
    
    '''
    Setup when this is the next screen, and the previous screen was not the same screen
    '''
    def setup(self):
        pass
    
    '''
    Get a string which would have all options
    '''
    def _get_options_str(self):
        print_str = ""
        for o in self.options:
            print_str += "\n[" + o.detectChar + "]: " + o.display
        return print_str
    
    '''
    Get the screen header string
    '''
    def _get_header_str(self):
        pass
    
    '''
    Prints the separator between screens
    '''
    def print_separator(self):
        print("=============================================================================")
    
    '''
    Do user actions
    '''
    def user_actions(self):
        print(self._get_header_str() + "\n" + self._get_options_str() + "\n")
        self.user_input = input("Enter input: ")
        while not self._is_valid_input():
            self.user_input = input("Invalid input, enter valid input: ")
    
    '''
    Return True if the user input is valid, otherwise return False
    '''  
    def _is_valid_input(self) -> bool:
        for o in self.options:
            if self.user_input == o.detectChar:
                return True
        return False
    
    '''
    Get screen from corresponding user input
    '''
    def get_next_screen(self):
        for o in self.options:
            if self.user_input == o.detectChar:
                return o.newScreen
        return None
    
    '''
    Set the list that should be displayed, as a list with dictionaries (should come from SQL queries)
    The key_order should be the order of the columns, should match with keys
    The column_name_order should be the column names
    key_order and column_name_order should have the same length
    '''
    def _set_list(self, display_list, key_order, column_name_order) -> None:
        # Set list variables
        self.display_list = display_list
        if (len(key_order) != len(column_name_order)):
            raise Exception("key_order and column_name_order should have the same length")
        self.key_order = key_order
        self.column_name_order = column_name_order
        
    '''
    Writes a list to the console, in the user specified range
    '''
    def _write_list(self) -> None:
        
        # Get highest length of every entry (including header) of each column
        col_widths = [len(self.column_name_order[i]) for i in range(len(self.column_name_order))] # Length of each header
        for i in range(len(self.key_order)): # Search columns
            key = self.key_order[i]
            for j in range(len(self.display_list)):
                value_len = len(str(self.display_list[j][key]))
                if value_len > col_widths[i]:
                    col_widths[i] = value_len
        
        # Create and print the header
        total_length = 0
        header_str = ""
        for i in range(len(self.column_name_order)):
            total_length += col_widths[i]
            header_str += self.column_name_order[i] + (" " * (col_widths[i] - len(self.column_name_order[i])))
            if i < len(self.column_name_order) - 1:
                total_length += 1
                header_str += "|"
        print(header_str)
        print("-" * total_length)
        
        # Create and print the table
        for i in range(0, len(self.display_list)):
            row = self.display_list[i]
            row_str = ""
            for j in range(len(self.key_order)):
                row_str = row_str + ("%s" % (row[self.key_order[j]])) + (" " * (col_widths[j] - len(str(row[self.key_order[j]]))))
                if j < len(self.key_order) - 1:
                    row_str = row_str + "|"
            print(row_str)
    
class MainMenuScreen(Screen):
    
    def _get_header_str(self):
        return "Main menu, enter an option below."
        