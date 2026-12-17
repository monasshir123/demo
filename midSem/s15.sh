#!/bin/bash

echo " Q1.price INR 9999 ,Enter quantity "
read q1
echo " Q2.price INR 12999 ,Enter quantity "
read q2
echo " Q3.price INR 7139 ,Enter quantity "
read q3

subtotal=$(( $q1*9999 + $q2*12999 + $q3*7139 ))

echo "$subtotal"

	if [ $subtotal -lt 20000 ]
	then
		discount=$(( ( $subtotal * 5 ) / 100 ))
		echo " Discount Amt on $subtotal : $discount "
	elif [ $subtotal -lt 40000 ]
        then
                discount=$(( ( $subtotal * 1 ) / 10 ))
		echo " Discount Amt on $subtotal : $discount "
	elif [ $subtotal -gt 40000 ]
        then
                discount=$(( ( $subtotal * 3 ) / 10 ))	
		echo " Discount Amt on $subtotal : $discount "

	fi

 sum=$(( $subtotal - $discount ))
echo " Total bill: $sum "
echo " Please visit again ...... '\n' Thank you for choosing your own  outlet .."
