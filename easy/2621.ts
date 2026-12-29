// setTimeout이 millis 밀리초 뒤에 resolve를 부르게 해서, 그때 끝나는 Promise를 돌려준다
async function sleep(millis: number): Promise<void> {
    return new Promise((resolve) => setTimeout(resolve, millis));
}
