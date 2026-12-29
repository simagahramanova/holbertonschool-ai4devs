#include <stddef.h>
#include <stdio.h>

void print_combinations(void)
{
    for (int i = 0; i < 10; i++)
    {
        for (int j = i; j < 10; j++)
        {
            printf("%02d, ", i * 10 + j);
        }
    }

    printf("\n");
}

int calculate_factorial(int number, unsigned long long *factorial)
{
    if (number < 0 || number > 20 || factorial == NULL)
    {
        return 0;
    }

    *factorial = 1;
    for (int i = 1; i <= number; i++)
    {
        *factorial *= (unsigned long long)i;
    }

    return 1;
}

int main(void)
{
    unsigned long long factorial;

    printf("Combinations:\n");
    print_combinations();

    if (!calculate_factorial(5, &factorial))
    {
        fprintf(stderr, "Factorial input is out of range.\n");
        return 1;
    }

    printf("Factorial of 5: %llu\n", factorial);
    return 0;
}
