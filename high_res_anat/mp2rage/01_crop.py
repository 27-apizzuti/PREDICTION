"""Reduce bounding box to decrease filesize."""

import os
import subprocess
import numpy as np
import nibabel as nb

# =============================================================================
NII_NAMES = [
    '/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-T1_part-mag.nii.gz',
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-uni_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-inv1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-inv2_part-mag.nii.gz",

    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-T1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-uni_part-mag.nii.gz",

    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-T1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-uni_part-mag.nii.gz",

    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-T1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-uni_part-mag.nii.gz",

    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-T1_part-mag.nii.gz",
    "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-uni_part-mag.nii.gz"

    ]

OUTDIR = "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/mp2rage_pt35/01_crop"

# # subject 01
# RANGE_X = [80, 410]  # xmin xsize
# RANGE_Y = [7, 555]  # ymin ysize
# RANGE_Z = [1, 120]  # zmin, zsize

# # subject 03
# RANGE_X = [100, 385]  # xmin xsize
# RANGE_Y = [20, 536]  # ymin ysize
# RANGE_Z = [1, 120]  # zmin, zsize

# # subject 02
# RANGE_X = [100, 378]  # xmin xsize
# RANGE_Y = [46, 506]  # ymin ysize
# RANGE_Z = [1, 120]  # zmin, zsize

# subject 04
RANGE_X = [72, 423]  # xmin xsize
RANGE_Y = [29, 517]  # ymin ysize
RANGE_Z = [1, 120]  # zmin, zsize

# =============================================================================
print("MP2RAGE Step 01: Crop region of interest.")

# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}\n".format(OUTDIR))

for i, f in enumerate(NII_NAMES):
    print("  Processing file {} ...".format(i+1))
    # Prepare output
    basename, ext = f.split(os.extsep, 1)
    basename = os.path.basename(basename)
    out_file = os.path.join(OUTDIR, "{}_crop.nii.gz".format(basename))

    # Prepare command
    command1 = "fslroi "
    command1 += "{} ".format(f)  # input
    command1 += "{} ".format(out_file)  # output
    command1 += "{} {} ".format(RANGE_X[0], RANGE_X[1])  # xmin xsize
    command1 += "{} {} ".format(RANGE_Y[0], RANGE_Y[1])  # ymin ysize
    command1 += "{} {} ".format(RANGE_Z[0], RANGE_Z[1])  # zmin zsize
    command1 += "0 -1 "  # tmin tsize
    # Execute command
    subprocess.run(command1, shell=True)

print('\n\nFinished.')
