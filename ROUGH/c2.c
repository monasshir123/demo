#include <stdio.h>

int main()
{
    FILE *fp;
    char text[100];

    fp=fopen("data1.txt","w");
    fprintf(fp,"Hello MCA Students.\n");
    fclose(fp);

    fp=fopen("data.txt","a");
    fprintf(fp,"Welcome to C Programming.\n");
    fclose(fp);

    fp=fopen("data.txt","r");

    while(fgets(text,100,fp))
        printf("%s",text);

    fclose(fp);

    return 0;
}