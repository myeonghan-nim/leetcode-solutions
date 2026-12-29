// f(g(h(x)))는 맨 뒤 함수부터 계산되므로, 배열을 뒤에서부터 돌며 앞 함수의 결과를 다음 함수에 넣는다
type F = (x: number) => number;

function compose(functions: F[]): F {
    return function (x) {
        for (let i = functions.length - 1; i >= 0; i--) {
            x = functions[i](x);
        }
        return x;
    };
}
