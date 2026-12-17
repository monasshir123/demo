#!/bin/bash

	echo " Enter basic salary "
	read basic

hra=$(( $basic * 2 / 10 ))
da=$(( $basic * 4 / 10 ))
gross=$(( $basic + $hra + $da ))


	if [ $gross -ge 60000 ]
	then
		echo " Employee Gross salary is greater than INR60000 "
	elif [ $gross -gt 30000 ] && [ $gross -lt 60000 ]
	then
		echo " Employee Gross salary in b/w INR30000 and INR60000 "
	else
		echo " Employee Gross salary is less than INR30000 "
	fi
