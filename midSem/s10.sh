#!/bin/bash


display()
{

	echo "Script name: $0 "
	for num in "${arr[@]}"
	do
		echo "$num"
	done
}
display1()
{

        for num in "$@"
        do
                echo "$num"
        done
}
display1 10 23 44 37 283 289 2738
echo " Enter Array element "
read -a arr
display
