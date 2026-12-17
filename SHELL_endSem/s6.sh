#!/bin/bash

echo " enter element od matrix"

for((i=0;i<9;i++))
do
	read  arr[$i]
done

for ((i=0; i<3; i++))
do
	for (( j=0; j<3; j++ ))
	do
		echo -n "${arr[$((3*i+j))]}"
	done
	echo
done
