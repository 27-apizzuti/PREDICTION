"""Upsample each image to 2 times the resolution.

NOTE: This is important to preserve the single voxel level fine details such as the intracortical vessels
"""

import os
import subprocess
import numpy as np
import nibabel as nb

# =============================================================================
NII_NAMES = [
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-01_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-02_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-03_crop.nii.gz",
    
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-01_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-02_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-03_crop.nii.gz",
    
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-01_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-02_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-03_crop.nii.gz",
    
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-01_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-02_crop.nii.gz",
    "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/00_crop/sub-01_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-03_crop.nii.gz",
    ]

OUTDIR = "/mnt/e/PREDICTION/sub-01/sess-01/derivatives/meso_veins/02_upsample"

# PATH_PROGRAM = "/home/faruk/c3d-1.1.0-Linux-x86_64/bin/"

# =============================================================================
# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}\n".format(OUTDIR))

# =============================================================================
for i, f in enumerate(NII_NAMES):
    print("  Processing file {}...".format(i+1))
    # Prepare output
    basename, ext = f.split(os.extsep, 1)
    basename = os.path.basename(basename)
    out_file = os.path.join(OUTDIR, "{}_ups2X.nii.gz".format(basename))

    # Prepare command
    command = "c3d {} ".format(f)
    command += "-interpolation Cubic "
    command += "-resample 200% "
    command += "-o {}".format(out_file)
    # Execute command
    subprocess.run(command, shell=True, check=True)

print('\n\nFinished.')
