#!/bin/bash

fact()
{
	n=$1
	if [ $1 -eq 0 ]
	then
		return 1
	else

	return $(($fact ($n-1) * $n))
	fi
}

n=5

fact $n
result=$?

echo "$result"
