# password making 

#!/bin/bash

check_upper(){
	if [[ $password =~ [A-Z] ]]
	then
		return 0
	else	return 1
	
	fi
	     }
check_lower(){
        if [[ $password =~ [a-z] ]]
        then
                return 0
        else    return 1
          
        fi
             }
check_special(){
        if [[ $password =~ [^a-zA-Z0-9] ]]
        then
                return 0
        else    return 1
          
        fi
             }
check_digit(){
        if [[ $password =~ [0-9] ]]
        then
                return 0
        else    return 1
          
        fi
             }
	
check_length(){
        if [[ ${#password} -ge 8 ]]
        then
                return 0
        else    return 1
          
        fi
             }
echo " Enter the Password "
read -s password
echo

check_upper
	if [ $? -eq 0 ]
	then
		echo " Upper case : Yes"
	else
		echo " Upper case : No"
	fi
check_lower
        if [ $? -eq 0 ]
        then
                echo " Lower case : Yes" 
        else
                echo " Lower case : No"
        fi
check_special
        if [ $? -eq 0 ]
        then
                echo " Special case : Yes" 
        else
                echo " Special  case : No"
        fi
        
check_digit
        if [ $? -eq 0 ]
        then
                echo " Special case : Yes"
        else    
                echo " Special  case : No"
        fi

check_length
        if [ $? -eq 0 ]
        then
                echo "  minimum length satisfy  : Yes" 
        else
                echo " Minimum length satisfy  : No"
        fi
if check_upper && check_lower && check_digit && check_special && check_special 
then
	echo " Password satisfied all conditions "
else
	echo " Password not satisfied all conditions"
fi

