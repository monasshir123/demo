#include<stdio.h>

struct student{

	char name[50];
	int roll;
	float marks;

};


int main(){

	struct student s[2];

for(int i=0;i<2;i++){

	scanf("%s",s[0].name);
	scanf("%d",s[0].roll);
	scanf("%.2f",s[0].marks);

	}

printf("Student detail: \n");

for(int i=0;i<2;i++){

        printf("%s",s[0].name);
        printf("%d",s[0].roll);
        printf("%.2f",s[0].marks);
   
        }

return 0;

}
