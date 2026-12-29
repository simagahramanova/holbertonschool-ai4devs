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

int calculate_factorial(int number)
{
    int result = 1;

    for (int i = 1; i < number; i++)
    {
        result *= i;
    }

    return result;
}

int main(void)
{
    printf("Combinations:\n");
    print_combinations();
    printf("Factorial of 5: %d\n", calculate_factorial(5));
    return 0;
}
