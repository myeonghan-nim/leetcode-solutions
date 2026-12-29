// 세 함수가 같은 변수 value를 함께 기억하는 클로저다. ++value와 --value는 값을 바꾼 뒤의 값을 돌려준다
type Counter = {
    increment: () => number;
    decrement: () => number;
    reset: () => number;
};

function createCounter(init: number): Counter {
    let value = init;
    return {
        increment: () => ++value,
        decrement: () => --value,
        reset: () => (value = init),
    };
}
