import logging
import sys
from machine_learning_project import logger


from src.machine_learning_project.exception import CustomException

if __name__ == "__main__":
     logging.info("Starting the application...")

     try:
            # Simulating an error for demonstration purposes
            result = 10 / 0  # This will raise a ZeroDivisionError
     except Exception as e:
        logging.error(f"An error occurred: {e}")
        raise CustomException("An error occurred during execution.", errors=sys) from e
     