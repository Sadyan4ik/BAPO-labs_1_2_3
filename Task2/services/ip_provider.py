from abc import ABC, abstractmethod

class IPProvider(ABC):
    @abstractmethod
    def get_ip(self) -> str:
        """Возвращает IP-адрес как строку"""
        pass

