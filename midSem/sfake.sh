#!/bin/bash
#!/bin/bash

for (( i=1; i<=7; i++ ))
do
    for (( j=7; j>=i; j-- ))
    do
        echo -n " "
    done

    for (( k=1; k<=2*i-1; k++ ))
    do
        if (( k == 1 || i == 7 || k == 2*i-1 ))
        then
            echo -n "* "
        else
            echo -n "  "
        fi
    done

    echo
done
