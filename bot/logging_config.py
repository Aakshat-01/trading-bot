import logging

def setup_logging():
    logger = logging.getLogger('trading_bot')
    logger.setLevel(logging.DEBUG)
    
    # Avoid adding handlers multiple times
    if not logger.handlers:
        # File handler
        fh = logging.FileHandler('trading_bot.log')
        fh.setLevel(logging.DEBUG)
        
        # Console handler - we will keep it simple since we're using Rich in CLI, but standard logging can still go to console
        ch = logging.StreamHandler()
        ch.setLevel(logging.WARNING) # Only log warnings and above to console from standard logger
        
        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        logger.addHandler(fh)
        logger.addHandler(ch)
        
    return logger
