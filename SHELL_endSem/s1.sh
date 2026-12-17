#!/bin/bash

read -p "enter the price of product 1: " pr1


read -p " enter the quantity of product 1 : " q1

read -p "enter the price of product 2: " pr2

           
read -p " enter the quantity of product 2 : " q2


read -p "enter the price of product 3: " pr3

           
read -p " enter the quantity of product 3 : " q3

t1=$((pr1*q1))
t2=$((pr2*q2))
t3=$((pr3*q3))

subtotal=$((t1+t2+t3))

echo "SubTotal Amountnt : $subtotal "


	if [ "$subtotal" -ge 10000 ]
	then
		discount=$((subtotal*2/10))
	elif [ "$subtotal" -ge 5000 ]
	then
		discount=$((subtotal/10))
	elif [ "$subtotal" -ge 2000 ]
	then
		discount=$((subtotal*5/100))
	else
		discount=0
	fi

echo "Discount : $discount"

echo "$0"

if [ -r "s2.sh" ]
then 
	echo " read permission is ok ..."
else 
	echo " Read permission is denied ..."
fi
         



