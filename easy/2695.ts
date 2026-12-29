// + 연산자는 객체의 valueOf()를, String()은 toString()을 부르므로, 두 메서드가 각각 원소의 합과 대괄호로 감싼 문자열을 돌려주게 한다
class ArrayWrapper {
    private nums: number[];

    constructor(nums: number[]) {
        this.nums = nums;
    }

    valueOf(): number {
        return this.nums.reduce((sum, num) => sum + num, 0);
    }

    toString(): string {
        return `[${this.nums.join(",")}]`;
    }
}
