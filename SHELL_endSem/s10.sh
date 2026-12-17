#!/bin/bash


n=21
sum=0
for(( i=1; i<n; i++ ))
do

	if (( n%10 == 0 ))
	then
		echo "$i"
		sum=$((sum+i))
	fi
done
