#!/bin/bash
check_num() {

	num=$1

	for x in "${arr[@]}"
	do
		if [ "$x" -eq "$num" ]
		then
			return 0
		fi
	done
	
	return 1
	   
	    }

echo " Enter numbers { each seperated } "
read -a numbers

arr=()
unique=()
duplicate=()

	for num in "${numbers[@]}"
	do
		check_num "$num"
		if [ $? -eq 0 ]
		then
		 	duplicate+=("$num")	
		else
			arr+=("$num")
			unique+=("$num")
		fi
	done

echo " Unique no : ${unique[*]}"
echo " Duplicate no : ${duplicate[*]}"
echo " given  no : ${numbers[*]}"
