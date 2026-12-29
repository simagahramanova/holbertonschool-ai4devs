#include <stddef.h>
#include <stdio.h>

int calculate_sum(const int numbers[], int size, int *total)
{
    if (numbers == NULL || total == NULL || size <= 0)
    {
        return 0;
    }

    *total = 0;
    for (int i = 0; i < size; i++)
    {
        *total += numbers[i];
    }

    return 1;
}

int calculate_average(int total, int size, int *average)
{
    if (average == NULL || size <= 0)
    {
        return 0;
    }

    *average = total / size;
    return 1;
}

int main(void)
{
    int numbers[] = {10, 20, 30, 40, 50};
    int size = 5;
    int total;
    int average;

    if (!calculate_sum(numbers, size, &total) ||
        !calculate_average(total, size, &average))
    {
        fprintf(stderr, "Unable to calculate sum and average.\n");
        return 1;
    }

    printf("Total: %d\n", total);
    printf("Average: %d\n", average);
    return 0;
}
