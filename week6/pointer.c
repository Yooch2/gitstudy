#include <stdio.h>

int main() {
    int arr[5] = {10, 20, 30, 40, 50};
    int *p = arr;          // 배열명 = 첫 원소의 주소

    printf("%d\n", *p);        // 10   : p가 가리키는 값
    printf("%d\n", *(p + 2));  // 30   : 2칸 뒤 원소
    printf("%d\n", p[2]);      // 30   : 위와 완전히 같은 표현
    printf("%d\n", *p + 2);    // 12   : 값에 2를 더한 것 (괄호 위치 주의!)

    // 포인터 +1 은 1바이트가 아니라 '자료형 크기'만큼 이동한다
    printf("%p\n", (void*)p);        // 예: 0x16d1b7a30
    printf("%p\n", (void*)(p + 1));  // 예: 0x16d1b7a34  (+4바이트)

    return 0;
}
