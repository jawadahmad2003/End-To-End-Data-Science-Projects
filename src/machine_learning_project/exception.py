import sys
from src.machine_learning_project.logger import logging

def error_message_detaile(error_message: str, errors: sys):
    """
    Function to return detailed error message.

    Args:
        error_message (str): Error message.
        errors (sys): System information.

    Returns:
        str: Detailed error message.
    """
    _, _, exc_tb = errors.exc_info()
    line_number = exc_tb.tb_lineno
    file_name = exc_tb.tb_frame.f_code.co_filename
    detailed_error_message = f"Error occurred in script: [{file_name}] at line number: [{line_number}] error message: [{error_message}]"
    return detailed_error_message


class CustomException(Exception):
    def __init__(self, message, errors: sys):

        super().__init__(message)
        self.message = error_message_detaile(error_message, errors=errors)


        def __str__(self):
            return self.message


        logging.error(message)
        super().__init__(self.message)             
