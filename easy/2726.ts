// 계산하는 메서드마다 결과를 바꾼 뒤 this를 돌려주면, 돌려받은 객체에 바로 다음 메서드를 이어 부를 수 있다
class Calculator {
    private result: number;

    constructor(value: number) {
        this.result = value;
    }

    add(value: number): Calculator {
        this.result += value;
        return this;
    }

    subtract(value: number): Calculator {
        this.result -= value;
        return this;
    }

    multiply(value: number): Calculator {
        this.result *= value;
        return this;
    }

    divide(value: number): Calculator {
        if (value === 0) {
            throw new Error("Division by zero is not allowed");
        }
        this.result /= value;
        return this;
    }

    power(value: number): Calculator {
        this.result **= value;
        return this;
    }

    getResult(): number {
        return this.result;
    }
}
