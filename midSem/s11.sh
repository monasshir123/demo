# A good function should sometimes check whether the requied number of arguments was supplied


#!/bin/bash

add()
{

	if [ $# -lt 2 ]
	then
		echo " Error: Please Provide 2 number for Adding "
		return 1
	else
		Sum=$(( $1 + $2 ))
		echo " Summation is : $Sum"
	fi

return 0
}
add 12 789
