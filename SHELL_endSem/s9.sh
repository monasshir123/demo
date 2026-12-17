#!/bin/bash

fun()
{

	echo " Array element "

	sum=0
	for num in "$@"
	do
		echo "$num"
		((sum+=num))
	done

	echo "$sum"
}

arr=(10 20 30 40 50 60 70 80 90)

fun "${arr[@]}"
