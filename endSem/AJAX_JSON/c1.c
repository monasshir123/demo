#include <stdio.h>

int main()
{
    FILE *fp;
    char data[100];

    // Writing into file
    /*fp = fopen("student.txt", "w");

    if(fp == NULL)
        return 1;

    fprintf(fp, "Welcome to C Programming");
    fclose(fp);
    */
    // Reading from file
    // fp = fopen("student.txt", "r");

    // if(fp == NULL)
    //     return 1;

    // fgets(data, sizeof(data), fp);

    // printf("%s", data);

    // fclose(fp);
    // Reading from file
        fp = fopen("student.txt", "r");

        if(fp == NULL)
            return 1;

        while(fgets(data, sizeof(data), fp) != NULL)
        {
            printf("%s", data);
        }

        fclose(fp);

    // Appending into file
    fp = fopen("student.txt", "a");

    if(fp == NULL)
        return 1;

    fprintf(fp, "\nFile Handling in C\n Md Monasshir");

    fclose(fp);

    return 0;
}