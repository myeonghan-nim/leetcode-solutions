// for...in은 객체의 키나 배열의 인덱스를 하나씩 꺼낸다. 하나라도 꺼내지면 비어 있지 않은 것이므로 바로 false를 돌려주어 크기와 상관없이 끝난다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };
type Obj = Record<string, JSONValue> | JSONValue[];

function isEmpty(obj: Obj): boolean {
    for (const _ in obj) {
        return false;
    }
    return true;
}
