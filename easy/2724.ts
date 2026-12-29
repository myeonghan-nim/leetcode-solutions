// sort에 넘기는 비교 함수가 음수를 돌려주면 a가 앞에 온다. fn 값의 차이를 돌려주면 fn 값의 오름차순으로 정렬된다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };
type Fn = (value: JSONValue) => number;

function sortBy(arr: JSONValue[], fn: Fn): JSONValue[] {
    return arr.sort((a, b) => fn(a) - fn(b));
}
