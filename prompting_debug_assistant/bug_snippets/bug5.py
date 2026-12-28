// Bug 5: Array Error

#include <stdio.h>

int main()
{
    int numbers[5] = {10, 20, 30, 40, 50};
    int i;
    int sum = 0;

    printf("Array Program\n");

    for (i = 0; i <= 5; i++)
    {
        sum = sum + numbers[i];
    }

    printf("Total:");
    printf("%d\n", sum);

    return 0;
}
