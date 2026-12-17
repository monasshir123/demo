#infinite loop example
#!/bin/bash
while true
do
	echo "1.Apple"
	echo "2.Sumsung"
	echo "3.exit"
	read choice

	if [ $choice -eq 1 ]
	then
		echo " Apple customer Welcome ! I hope you're well and good ..."
		
	elif [ $choice -eq 2 ]
	then 
		echo " Sumsung customer Warm Welcome ! I hope Your incredible journery is going on ....."
	elif [ $choice -eq 3 ]
	then
		break
	else
		echo " Invalid Option Pick "
	fi
done

