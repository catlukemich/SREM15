import abc

class IntervalExecutor():

    executors = []

    def __init__(self, executor_function = None, interval = 100) -> None:
        self.executor_function = executor_function
        self.interval = interval # <-- Interval time is milliseconds .
        self.time = 0
        self.time_so_far = 0

    def update(self, delta_ms):
        self.time += delta_ms
        self.time_so_far += delta_ms
        if self.time > self.interval:
            self.time = self.time - self.interval
            self.execute(self.time_so_far)
            if self.executor_function:
                self.executor_function(self.time_so_far)

    def setInterval(executor_function, interval = 1000):
        executor = IntervalExecutor(executor_function, interval)
        IntervalExecutor.executors.append(executor)


    @abc.abstractmethod
    def execute(self, time_so_far = 0):
        pass