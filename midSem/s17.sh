#!/bin/bash

echo " Enter the number "
read num
greater()
{
temp=$1
great=0

	while [ $temp -gt 0 ]
	do 
		rem=$(( temp%10 )) 
		if [ $rem -gt $great ]
		then
			great=$rem
		fi
		temp=$(( temp/10 ))
	done
echo $great
}


echo " greaterest no=$( greater "$num" ) "

