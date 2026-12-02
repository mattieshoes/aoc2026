#!/bin/bash

sort inputs/1|uniq -c|sort -nr|awk 'NR<4 {print $2}'|dc -e '???**p'
sort inputs/1|uniq -c|sort -n|awk 'NR<4 {print $2}'|dc -e '???**p'
