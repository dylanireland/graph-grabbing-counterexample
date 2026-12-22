#!/bin/sh
# Builds both search programs, makes the eight runs of section 3 of zero-one.md with each of them, compares the results
# with expected1.txt and expected2.txt, and checks that the one counterexample found is the board zero-one.
# Needs a C++17 compiler and Python 3. Takes about four minutes with one processor core.
#
#     sh search/run.sh           the programs and their output go to the folder search
#     sh search/run.sh FOLDER    they go to FOLDER
set -e
mkdir -p "${1:-$(dirname "$0")}"
OUT=$(cd "${1:-$(dirname "$0")}" && pwd)
cd "$(dirname "$0")"
for p in 1 2; do
  ${CXX:-c++} -O3 -march=native -std=c++17 search$p.cpp -o "$OUT/search$p"
  for run in "11 11 20" "8 12 20" "7 13 20" "6 14 20" "5 15 20" "4 16 20" "3 17 20" "2 18 20"; do
    echo "== search$p $run"
    "$OUT/search$p" $run
  done > "$OUT/output$p.txt"
  diff expected$p.txt "$OUT/output$p.txt"
  echo "search$p: the results are the expected ones"
done
python3 same_board.py "$OUT/output1.txt" "$OUT/output2.txt"
