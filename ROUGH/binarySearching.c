#include<stdio.h>
int main(){
    int A[7]={10,20,30,40,50,60,70};
    int a=0;
    int b=7;
    int mid;
    int key=70;

    for(int i=0;i<7;i++){
        mid=(a+b)/2;
        if(A[mid]==key){
            printf("Element is fount at position %d",mid+1);
            break;
        }
        else if (key<A[mid]){
            b=mid;

        }
        else{
            a=mid;
        }
        
    }
    return 0;

}