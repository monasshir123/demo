#!/bin/bash

# Function to calculate the square of a number
square() {
  local num=$1
  echo $((num * num))
}

# Function to calculate the cube of a number
cube() {
  local num=$1
  echo $((num * num * num))
}

# Get the number from the user
read -p "Enter a number: " number

# Check if the input is a valid number
if ! [[ "$number" =~ ^[0-9]+$ ]]; then
  echo "Invalid input. Please enter a positive integer."
  exit 1
fi

# Calculate and print the square
square_result=$(square "$number")
echo "Square of $number is: $square_result"

# Calculate and print the cube
cube_result=$(cube "$number")
echo "Cube of $number is: $cube_result"

exit 0
