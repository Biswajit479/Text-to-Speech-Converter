import os

def error_message_detail(error, error_detail):
    """
    It takes an error and an error details and returns a string with file name, line number
    
        
    Returns:
        The error message is being returned
    """
    
    _,_,exc_tb = error_detail.exc_info()
    filename = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
    error_message = f"Error occured pyhton script name [{filename}] line number [{exc_tb.tb_lineno}] error message [{str(error)}]"
    
    return error_message

# Custom exception class that take a error message and error detail and retur formated error message
class TTSException(Exception):
    def __init__(self, error_message, error_detail):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail)
        
    def __str__(self):
        return self.error_message