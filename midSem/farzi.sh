#bash
#!/bin/bash

echo "Enter first file name:"
read -r file1

echo "Enter second file name:"
read -r file2

if [ ! -e "$file1" ] || [ ! -e "$file2" ]
then
    echo "File does not exist"
    exit 1
fi

p1=$(stat -c "%a" "$file1")
p2=$(stat -c "%a" "$file2")

if [ "$p1" = "$p2" ]
then
    echo "Permissions are same"
else
    echo "Permissions are different"
fi
