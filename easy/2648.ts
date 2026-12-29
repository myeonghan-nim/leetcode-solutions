// yield에서 멈췄다가 next()가 불릴 때마다 이어서 돌므로, 끝없는 반복문 안에서 이웃한 두 수만 기억하며 한 칸씩 나아간다
function* fibGenerator(): Generator<number, any, number> {
    let current = 0;
    let next = 1;
    while (true) {
        yield current;
        [current, next] = [next, current + next];
    }
}
