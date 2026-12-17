#!/bin/bash

arr=(12 13 14 15 16)

unset 'arr[2]'

echo " ${arr[@]}"

arr+=(123)

echo " After adding : ${arr[@]} "

arr[3]=55

echo " After modifying :${arr[@]}"

for num in "${arr[@]}"
do 
	echo "$num"
done

echo " Total no of elment : ${#arr[@]}"

echo "first element :${arr[0]}"


echo " matrix"

matrix=(
	10 20 30
	40 50 60
	70 80 90
	)

echo " ${matrix[@]}"

echo " Matrix format "

for (( i=0; i<3; i++ ))
do
	for(( j=0; j<3; j++ ))
	do 
		echo -n " ${matrix[3*i+j]}"
	done
	echo
done
