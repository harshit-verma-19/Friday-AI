from abc import ABC, abstractmethod


class Speech(ABC):
    @abstractmethod
    def speak(self, text: str) -> None:
        raise NotImplementedError
