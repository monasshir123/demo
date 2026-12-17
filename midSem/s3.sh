# palindrome shell scripting ...

#!/bin/bash

echo " Enter a no "
read n
result=0
ori=$n
	while [ $n -gt 0 ]
	do
		rem=$(( $n % 10 ))
		result=$((result*10 + rem ))
		n=$((n / 10))
	done
	 
		
	if (( result == ori ))
	then

		echo " no is Palindrome...."
	
	else
		echo " no is Not palindrome ..."

	fi
