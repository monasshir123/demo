#!/bin/bash


	echo "Enter two no "

	read a b
	

	echo " prime no b/w $a and $b "

	for (( n = $a + 1 ; n < b ; n++ ))
	do

		   flag=1 
		for (( i = 2 ; i < n ; i++ ))
		do
			if (( n % i == 0 )) 
			then
			flag=0 
			break
			fi
		done
	
		if (( flag == 1 ))
		then
			echo " $n "
		fi
	

	done	
			
