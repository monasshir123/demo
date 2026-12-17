

#include<stdio.h>
#include<stdlib.h>


int main(){

	int *arr;

	int sum=0 ;

	arr=(int*)malloc(5*sizeof(int));

	if(arr == NULL){
	return 1;
			}
	
	for(int i=0;i<5;i++){
		
		scanf("%d",&arr[i]);
		sum=sum+arr[i];	
		}
	printf("Sum of Array elememnt : %d",sum);

	free(arr);

	return 0;

}
	

