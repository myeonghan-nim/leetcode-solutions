from threading import Event


class Foo:
    # first가 끝나면 첫 이벤트를, second가 끝나면 둘째 이벤트를 켜고, 뒤 단계는 앞 이벤트가 켜질 때까지 기다린다
    # 시간 복잡도: 모든 연산 O(1)

    def __init__(self):
        self.first_done = Event()
        self.second_done = Event()

    def first(self, printFirst: 'Callable[[], None]') -> None:
        printFirst()
        self.first_done.set()

    def second(self, printSecond: 'Callable[[], None]') -> None:
        self.first_done.wait()
        printSecond()
        self.second_done.set()

    def third(self, printThird: 'Callable[[], None]') -> None:
        self.second_done.wait()
        printThird()
