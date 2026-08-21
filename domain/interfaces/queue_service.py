from abc import ABC, abstractmethod

class QueueService(ABC):
    @abstractmethod
    def enqueue(self, item):
        pass

    @abstractmethod
    def dequeue(self):
        pass

    @abstractmethod
    def update(self, item):
        pass
