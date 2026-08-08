"""
Core application class for F.R.I.D.A.Y.
"""

from interfaces.gui.friday_interface import FridayInterface
from core.bootstrap import Bootstrap
from core.command_processor import CommandProcessor
from core.service_keys import ServiceKeys


class FridayApp:
    """
    Main application class.
    """

    def __init__(self) -> None:
        self.bootstrap = Bootstrap()

    def run(self) -> None:
        self.bootstrap.initialize()

        context = self.bootstrap.context

        logger = context.get(ServiceKeys.LOGGER)
        config = context.get(ServiceKeys.CONFIG)
        desktop = context.get(ServiceKeys.DESKTOP)

        processor = CommandProcessor(context)

        logger.info("=" * 50)
        logger.info("%s %s", config["app"]["name"], config["app"]["version"])
        logger.info(config["app"]["description"])
        logger.info("=" * 50)

        logger.info("FRIDAY is ready.")

        interface = FridayInterface(processor)

        interface.run()

        desktop.shutdown()
