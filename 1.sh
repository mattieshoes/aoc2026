#!/bin/bash

# sorts input, counts with uniq -c, sorts numerically, 
# awk grabs the first 3 values and prints them
# dc calculates the product 

sort inputs/1|uniq -c|sort -nr|awk 'NR<4 {print $2}'|dc -e '???**p'
sort inputs/1|uniq -c|sort -n|awk 'NR<4 {print $2}'|dc -e '???**p'
