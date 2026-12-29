// 나머지 매개변수(...args)가 넘어온 인자를 모두 배열로 모아 주므로 그 길이가 인자의 개수다
type JSONValue = null | boolean | number | string | JSONValue[] | { [key: string]: JSONValue };

function argumentsLength(...args: JSONValue[]): number {
    return args.length;
}
