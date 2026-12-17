#!/bin/bash

echo " Enter Password: "
read password
echo " Enter confirm Password : "
read confirm 

	if [ ${#password} -lt 8 ]
	then
		echo " Pasword is invalid "
		echo " Password must contain atleast 8 character "
	elif [ ! $password =~ [1-9] ]
	then
		echo " Password is Invalid due to missing atleast criteria "
		echo " Password mus contain atleat 1 digit "
	elif [ $password != $confirm ]
	then 
		echo " Password is invalid"
		echo " Password do not match "
	else
		echo " Password valid "
	fi
