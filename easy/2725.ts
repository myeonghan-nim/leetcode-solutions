// setInterval은 t 밀리초가 지난 뒤에야 처음 부르므로 fn을 먼저 한 번 부르고, 반복 예약을 clearInterval로 멈추는 함수를 돌려준다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };
type Fn = (...args: JSONValue[]) => void;

function cancellable(fn: Fn, args: JSONValue[], t: number): Function {
    fn(...args);
    const timer = setInterval(() => fn(...args), t);
    return () => clearInterval(timer);
}
