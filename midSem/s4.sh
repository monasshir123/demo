# all the factor & detemine no is perfect
#!/bin/bash

echo " Enter a No ..."
read n
sum=0

	echo " Factor of $n are : "
	for (( i=1  ; i < n ; i++ ))
	do
		if (( n % i == 0 ))
		then 
			echo "$i"
			sum=$(( sum + i ))
		fi
	done


	if (( sum == n ))
	then 
		echo " $n is a perfect "

	else 
		echo " $n is not perfect "
	fi

	
