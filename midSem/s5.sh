#!/bin/bash

echo "Enter first file Name "
read file1


echo " File1: $file1 "
ls -l "$file1" | awk '{ print " Owner : " , $3, "\nGroup:", $4, "\nPermissions:" , $1 }'


echo "_________________________________________________"



echo " Enter second file Name "
read file2
echo " File2: $file2 "
ls -l "$file2" | awk '{ print " Owner : " , $3, "\nGroup:", $4, "\nPermissions:" , $1 }'


echo "_________________________________________________"      



echo " Mode of operation on given File ..."

echo " 1. Add execute permission for owner"
echo " 2. Remove Permission from Others "
echo " 3. copy Permission of file1 to file2.."
echo " 4. Compare permission of two file "

read -p " Enter the Choice [1-4] " choice


case $choice in

1)
	chmod u+x "file1"
	chmod u+x "file2"
	echo " Execute Perission added for owner on both file  "
;;

2)
	chmod o-r "file1"
	chmod o-r "file2"
	echo " Read permission removed from others "
;;

3)

	chmod --reference="$file1" "$file2"
	echo " Permission copied successfully...."

;;

4)

	perm1=$( stat -c "%a" "$file1" )

	perm2=$( stat -c "%a" "$file2" )

		if [ "$perm1" == "$perm2" ]
		then
			echo "Both file have  same Permission  "

		else 
			echo " Both file have diffent Permissions. "

		fi
;;

		
*)
	echo " Invalid Option "
;;

esac
