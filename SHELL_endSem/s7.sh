#!/bin/bash

arr=(12 34 55 77 55 77 44 55 )
sum=0
for num in "${arr[@]}"
do
	((sum+=num))
done

echo " $sum"
