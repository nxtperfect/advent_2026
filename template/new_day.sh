#!/bin/sh
files=`ls ./ | sed -e s/[^0-9]//g`
number=0

for file in $files
do
  echo $file
  tmp=$((file-"0"))
  if [ "$tmp" -gt "$number" ]; then
    number=$tmp
  fi
done

newDay=$((number+1))

rsync -av --exclude='new_day.sh' . "../day$newDay/"

sed -i -e "s/XX/$newDay/g" "../day$newDay/solution.py"
sed -i -e "s/XX/$newDay/g" "../day$newDay/test_input.txt"
sed -i -e "s/XX/$newDay/g" "../day$newDay/input.txt"
