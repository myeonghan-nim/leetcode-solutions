// Promise.all로 두 Promise가 모두 끝나기를 함께 기다린 뒤, 나온 두 값을 더한다
type P = Promise<number>;

async function addTwoPromises(promise1: P, promise2: P): P {
    const [value1, value2] = await Promise.all([promise1, promise2]);
    return value1 + value2;
}
