#!/bin/bash
Prime()
{
num=$1

	for(( i=2; i<num ; i++ ))
	do
		if [ $((num%i)) -eq 0 ]
		then
			return 1
			break
		fi
	done
	return 0
}
echo " Enter Prime no "
read num
Prime $num
		if [ $? -eq 1 ]
		then
			echo " Not a prime No ...."
		else
			echo " this is prime no ..."
		fi

