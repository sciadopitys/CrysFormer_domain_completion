#!/bin/bash

for archive in input_chunks/*.tar.gz; do

    filename=$(basename "${archive}")
    filename="${filename%.tar.gz}"
    dirname="${filename%_[0-9][0-9]}"

    mkdir -p "${dirname}"
    tar -xzf "${archive}" -C "${dirname}"

done
