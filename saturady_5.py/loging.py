import logging

logging.basicConfig(filename="loggingfiletxt",level=logging.DEBUG)

logging.debug("Debug message")
logging.info("Program started")
logging.warning("Low memory")
logging.error("File not found")
logging.critical("System failure")