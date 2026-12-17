#include<stdio.h>

int main(){

	int a[5]={10,13,14,2,7};
	int i , j, temp;

	for(i=0;i<5;i++){
	temp=0;
	for(j=i+1;j<5;j++){
	if(a[i]>a[j]){
	temp=a[j];
	a[j]=a[i];
	a[i]=temp;
	}
	}
	}
	

	for(i=0;i<5;i++)
	printf("%d\t",a[i]);

return 0;

}
