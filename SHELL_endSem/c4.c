#include<stdio.h>
#include<stdlib.h>


int main(){

int *ptr;

ptr=(int*)calloc(5,sizeof(int));

	if(ptr == NULL ){
		return 1;
	}

for(int i=0;i<5;i++){

	scanf("%d",&ptr[i]);
	
		}
int large=0;
for(int i=1; i<5;i++){
	if(ptr[large]<ptr[i]){
		large=i;
		}
		}
printf("Large Value is : %d ",ptr[large]);
free(ptr);

return 0;
}
	
