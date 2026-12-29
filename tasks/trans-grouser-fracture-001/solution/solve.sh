#!/bin/sh
set -eu
workspace="${VLE_WORKSPACE_DIR:-/workspace}"
mkdir -p "$workspace"
printf '%s\n' '{"chronological_order":["inspection_b","inspection_d","inspection_a","inspection_c"],"cycles":{"inspection_a":[1,5,3,4,2],"inspection_b":[1,5,3,4,2],"inspection_c":[1,5,2,4,3],"inspection_d":[1,2,4,5,3]},"broken_grousers":{"inspection_a":[10,12],"inspection_b":[],"inspection_c":[10,11,12],"inspection_d":[10,12]}}' > "$workspace/answer.json"
