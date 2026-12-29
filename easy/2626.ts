// init에서 시작해 앞에서부터 원소를 하나씩 fn에 넣고, 그 결과를 다음 차례의 누적값으로 넘긴다
type Fn = (accum: number, curr: number) => number;

function reduce(nums: number[], fn: Fn, init: number): number {
    let accum = init;
    for (const num of nums) {
        accum = fn(accum, num);
    }
    return accum;
}
