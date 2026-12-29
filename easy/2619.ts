// 배열의 원형(prototype)에 메서드를 달면 모든 배열에서 부를 수 있다. 빈 배열이면 -1을, 아니면 마지막 원소를 돌려준다
interface Array<T> {
    last(): T | -1;
}

Array.prototype.last = function () {
    return this.length ? this[this.length - 1] : -1;
};
