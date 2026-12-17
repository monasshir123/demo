#!/bin/bash

#Write a shell script to count positive, negative, and zero values in an array.

arr=(12 -9 87 0 -4 9 0)
post=0
neg=0
zero=0


for num in "${arr[@]}"
do 

	if [ $num -gt 0 ]
	then
		((post++))
	elif [ $num -lt 0 ]
	then
		((neg++))
	else
		((zero++))
	fi
done
 
echo " Positive no: $post"
