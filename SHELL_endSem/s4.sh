#!/bin/bash

arr=(12 45 67 23 78 98)

read -p " Enter Key no: " key
found=0
for num in "${arr[@]}"
do 
	if [ $num -eq $key ]
	then
		echo "Key is found ..."
		found=1
		break
	fi
done

if [ $found -eq 1 ]
then 
	echo "Key is found definately "
else
	echo "Key is not found "
fi
 

