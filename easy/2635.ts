// 원소와 인덱스를 fn에 넣은 결과를 같은 자리에 담은 새 배열을 만든다
function map(arr: number[], fn: (n: number, i: number) => number): number[] {
    const mapped: number[] = new Array(arr.length);
    for (let i = 0; i < arr.length; i++) {
        mapped[i] = fn(arr[i], i);
    }
    return mapped;
}
