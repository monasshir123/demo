#include<stdio.h>

int main(){
	int n=5;
      int arr[5]={10,8,4,7,3};
	int i, j, temp;

	for(i=0;i<n;i++){

		for(j=1+i;j<n;j++){
			if(arr[i]>arr[j]){
				temp=arr[j];
				arr[j]=arr[i];
				arr[i]=temp;
					}
				}
	
			}
	for(i=0;i<n;i++){
	printf("%d ",arr[i]);
			}

return 0;

}
