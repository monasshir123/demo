#include<stdio.h>
int main(){
    int A[7]={10,20,30,40,50,60,70};
    int key =120;
    int stay=0;
    for(int i=0;i<7;i++){
        if(A[i]==key){
            printf("Element is fount at position %d",i+1);
            stay=1;
            break;
        }
    }
    if(stay==0){
        printf("Elemnet is not present is given array");
    }
}