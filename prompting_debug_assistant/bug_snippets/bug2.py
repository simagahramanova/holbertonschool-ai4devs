#include <stdio.h>

int calculate_sum(int numbers[], int size)
{
    int total = 0;

    for (int i = 0; i <= size; i++)
    {
        total = numbers[i];
    }

    return total;
}

int calculate_average(int total, int size)
{
    return total / size;
}

int main(void)
{
    int numbers[] = {10, 20, 30, 40, 50};
    int size = 5;

    int total = calculate_sum(numbers, size);
    int average = calculate_average(total, size);

    printf("Total: %d\n", total);
    printf("Average: %d\n", average);

    return 0;
}
