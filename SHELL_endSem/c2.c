#include<stdio.h>

int main(){

	int a[5]={10,8,4,7,3};
	int i, j, min,temp;

	for(i=0;i<5;i++){
		min=i;
			for(j=i+1;j<5-i;j++){
				if(a[j]<a[min]){
					min=j;
					
					}
						}
				temp=a[min];
				a[min]=a[i];
				a[i]=temp;
					
			}
for(i=0;i<5;i++){

	printf("%d ",a[i]);
		}

return 0;
}
