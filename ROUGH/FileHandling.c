#include<stdio.h>

int main(){
    FILE *ptr;
    ptr =fopen("data.txt","a+");
    char str[10];
    fputc('m',ptr);
   // printf("\n");
    fputs("monasshir",ptr);
    fgets(str,5,ptr);
    printf("our searching string: %s",str);

    fclose(ptr);
    
    return 0;

}