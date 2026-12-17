#!/bin/bash

arr=(12 33 55 3 65 76 33)

small=${arr[0]}
large=${arr[0]}

for num in "${arr[@]}"
do

	if [ $num -gt $large ]
	then
		large=$num
	fi

	if [ $num -lt $small ]
	then
		small=$num
	fi
done

echo "$small"
echo "$large"
