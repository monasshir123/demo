#!/bin/bash

echo "Multiplication table"

for ((i=1; i<=10; i++))
do
    for ((j=1; j<=5; j++))
    do
        echo -ne "$((i*j))\t"
    done
    echo
done