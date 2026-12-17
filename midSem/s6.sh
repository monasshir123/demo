#!/bin/bash
c=334

f=$( echo " scale=2; ($c*9/5) + 32 " | bc )

echo "$f"

