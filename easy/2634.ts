// 원소와 인덱스를 fn에 넣어 참으로 볼 수 있는 값이 나온 원소만 새 배열에 담는다
type Fn = (n: number, i: number) => any;

function filter(arr: number[], fn: Fn): number[] {
    const filtered: number[] = [];
    for (let i = 0; i < arr.length; i++) {
        if (fn(arr[i], i)) {
            filtered.push(arr[i]);
        }
    }
    return filtered;
}
