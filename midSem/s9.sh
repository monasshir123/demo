#!/bin/bash

is_prime() {

	num=$1
	
	if [ "$num" -lt 2 ]
	then
		return 1
	fi

for (( i=2 ; i<num ; i++ ))
do 
	if [ $((num%i)) -eq 0 ]
	then
		return 1;
	fi
done

return 0
}
#---------------------------------

echo " Enter the first no "
read -r first
echo " enter the second no "
read -r end
count=0


#--------------------------------
echo " Prime number are :"

for (( i=first ; i<=end ; i++ ))
do

	if is_prime "$i"
	then
		echo -n " $i "
		count=$((count+1))
	fi
done
echo
echo " no of prime no is : $count "
