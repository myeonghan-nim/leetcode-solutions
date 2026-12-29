// setTimeout으로 t 밀리초 뒤에 fn을 부르도록 걸어 두고, 그 예약을 clearTimeout으로 취소하는 함수를 돌려준다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };
type Fn = (...args: JSONValue[]) => void;

function cancellable(fn: Fn, args: JSONValue[], t: number): Function {
    const timer = setTimeout(() => fn(...args), t);
    return () => clearTimeout(timer);
}
