// 두 함수가 처음 받은 val을 기억하는 클로저다. ===와 !==로 비교해 조건에 맞으면 true를 돌려주고, 아니면 정해진 문구로 오류를 던진다
type ToBeOrNotToBe = {
    toBe: (val: any) => boolean;
    notToBe: (val: any) => boolean;
};

function expect(val: any): ToBeOrNotToBe {
    return {
        toBe(other) {
            if (val !== other) {
                throw new Error("Not Equal");
            }
            return true;
        },
        notToBe(other) {
            if (val === other) {
                throw new Error("Equal");
            }
            return true;
        },
    };
}
