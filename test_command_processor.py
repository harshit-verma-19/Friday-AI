from core.bootstrap import Bootstrap
from core.command_processor import CommandProcessor

bootstrap = Bootstrap()
bootstrap.initialize()

processor = CommandProcessor(bootstrap.context)

result = processor.process("focus Notepad")

if result is not True:
    raise RuntimeError("Command processor returned " "unexpected result.")

print("\nCOMMAND PROCESSOR TEST PASSED")
