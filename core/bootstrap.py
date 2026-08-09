"""
Application bootstrap for F.R.I.D.A.Y.
"""

from config.settings import Settings
from controllers.desktop.desktop_engine import DesktopEngine
from controllers.desktop.win32_backend import Win32Backend
from core.action_executor import ActionExecutor
from core.application_context import ApplicationContext
from core.logger import Logger
from core.service_keys import ServiceKeys
from database.schema import create_schema
from planner.planner import Planner
from skills.focus_window import FocusWindowSkill
from skills.list_windows import ListWindowsSkill
from skills.hello_skill import HelloSkill
from skills.open_application import OpenApplicationSkill
from skills.skill_manager import SkillManager
from skills.type_text import TypeTextSkill
from services.piper_tts import PiperTTS
from ai.llm_manager import LLMManager
from ai.providers.provider_factory import ProviderFactory


class Bootstrap:
    """
    Responsible for initializing the application.
    """

    def __init__(self) -> None:
        self.context = ApplicationContext()

    def initialize(self) -> None:

        config = Settings.get()
        logger = Logger.get_logger()

        llm = LLMManager(ProviderFactory.create(config))

        logger.info(
            "LLM Provider: %s (%s)",
            llm.provider_name,
            config["llm_provider"] if isinstance(config, dict) else config.llm_provider,
        )

        planner = Planner(llm)

        self.context.register(
            ServiceKeys.PLANNER,
            planner,
        )

        self.context.register(ServiceKeys.CONFIG, config)
        self.context.register(ServiceKeys.LOGGER, logger)

        create_schema()

        backend = Win32Backend()

        desktop = DesktopEngine(llm=llm)

        self.context.register(ServiceKeys.DESKTOP, desktop)

        skill_manager = SkillManager()
        skill_manager.register(HelloSkill(self.context))
        skill_manager.register(OpenApplicationSkill(self.context))
        skill_manager.register(FocusWindowSkill(self.context))
        skill_manager.register(TypeTextSkill(self.context))
        skill_manager.register(ListWindowsSkill(self.context))

        executor = ActionExecutor(skill_manager)

        self.context.register(ServiceKeys.SKILL_MANAGER, skill_manager)
        self.context.register(ServiceKeys.SKILLS, skill_manager)
        self.context.register(
            ServiceKeys.ACTION_EXECUTOR,
            executor,
        )
        self.context.register(
            ServiceKeys.LLM,
            llm,
        )

        tts = PiperTTS("voices/en_GB-jenny_dioco-medium.onnx")

        self.context.register(
            ServiceKeys.TTS,
            tts,
        )

        logger.info("Bootstrap completed successfully.")
