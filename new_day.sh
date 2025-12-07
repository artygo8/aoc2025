#!/bin/bash

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <prev_day> <new_day>"
    echo "Example: $0 d03 d04"
    exit 1
fi

PREV_DAY=$1
NEW_DAY=$2

if [ ! -d "$PREV_DAY" ]; then
    echo "Error: Directory $PREV_DAY does not exist."
    exit 1
fi

if [ -d "$NEW_DAY" ]; then
    echo "Error: Directory $NEW_DAY already exists."
    exit 1
fi

cp -r "$PREV_DAY" "$NEW_DAY"

# Rename files inside the new directory
for file in "$NEW_DAY"/*; do
    if [[ -f "$file" ]]; then
        filename=$(basename "$file")
        # Replace the previous day string with the new day string in the filename
        new_filename="${filename//$PREV_DAY/$NEW_DAY}"
        
        if [ "$filename" != "$new_filename" ]; then
            mv "$file" "$NEW_DAY/$new_filename"
        fi
    fi
done

echo "Created $NEW_DAY from $PREV_DAY"
