from pydoover.docker import run_app

from .application import Alert2InterfaceApplication
from .app_config import Alert2InterfaceConfig

def main():
    """
    Run the application.
    """
    run_app(Alert2InterfaceApplication(config=Alert2InterfaceConfig()))
