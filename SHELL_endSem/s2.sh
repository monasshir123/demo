#!/bin/bash

if [ -d "s3.sh" ]
then 
	echo " execute permission is ok..."
else 
	echo " execute permission is no valid "
fi 
echo $?
