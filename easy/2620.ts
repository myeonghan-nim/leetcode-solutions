// 안쪽 함수가 바깥 함수의 변수 n을 계속 기억하는 클로저다. n++은 지금 값을 돌려준 뒤에 1을 늘린다
function createCounter(n: number): () => number {
    return function () {
        return n++;
    };
}
