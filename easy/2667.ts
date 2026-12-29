// 어떤 인자를 받든 무시하고 늘 "Hello World"를 돌려주는 함수를 만들어 돌려준다
function createHelloWorld() {
    return function (...args): string {
        return "Hello World";
    };
}
