#!/bin/bash

INPUT="$1"

if [ -z "$INPUT" ]; then
    echo "Usage: convert_nii.sh <DICOM_folder>"
    exit 1
fi

OUTPUT="$INPUT/nii"
mkdir -p "$OUTPUT"

for DICOM_DIR in "$INPUT"/*/; do
    dcm2niix -z y -f "S%s_%p_e%e" -o "$OUTPUT" "$DICOM_DIR"
done