from abc import ABC, abstractmethod


class Memory(ABC):
    @abstractmethod
    def store(self, key: str, value) -> None:
        raise NotImplementedError

    @abstractmethod
    def retrieve(self, key: str):
        raise NotImplementedError
