class TimeoutExecutor():

    executors = []

    def __init__(self, timeout_millis, callback):
        self.timeout = timeout_millis
        self.time = 0
        self.callback = callback


    def update(self, time_millis):
        self.time += time_millis
        if self.time > self.timeout:
            self.callback()
            TimeoutExecutor.executors.remove(self)

    @staticmethod
    def run_timeout(timeout, callback):
        executor = TimeoutExecutor(timeout, callback)
        TimeoutExecutor.executors.append(executor)