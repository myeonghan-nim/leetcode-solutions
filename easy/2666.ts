// 이미 불렸는지를 클로저 변수에 기억해 두고, 처음 한 번만 fn을 부른다. 그 뒤로는 undefined를 돌려준다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };
type OnceFn = (...args: JSONValue[]) => JSONValue | undefined;

function once(fn: Function): OnceFn {
    let called = false;
    return function (...args) {
        if (called) {
            return undefined;
        }
        called = true;
        return fn(...args);
    };
}
