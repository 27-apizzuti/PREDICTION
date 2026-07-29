"""Reduce bounding box to decrease filesize.

NOTE: I have determined the ranges either in ITKSNAP or FSLEYES. The ranges
should be close to the cortex and excapsulate the whole cortex. Avoid putting
the boundaries too close (i.e. one voxel away) form the cortex. Give a bit of a
margin (e.g. 10-20 voxels).
"""

import os
import subprocess
import numpy as np
import nibabel as nb

# =============================================================================
NII_NAMES = [
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-01.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-02.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-03.nii.gz",

    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-01.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-02.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-03.nii.gz",

    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-01.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-02.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-03.nii.gz",

    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-01.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-02.nii.gz",
    "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-03.nii.gz",
    ]

OUTDIR = "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/meso_veins/00_crop"

# -----------------------------------------------------------------------------
# sub-01
# RANGE_X = [52, 470]  # xmin xsize
# RANGE_Y = [1, 572]  # ymin ysize
# RANGE_Z = [1, 380]  # zmin zsize
# sub-02
# RANGE_X = [87, 376]  # xmin xsize
# RANGE_Y = [43, 502]  # ymin ysize
# RANGE_Z = [1, 380]  # zmin zsize
# # sub-03
# RANGE_X = [104, 371]  # xmin xsize
# RANGE_Y = [17, 529]  # ymin ysize
# RANGE_Z = [1, 355]  # zmin zsize
# # sub-04
# RANGE_X = [72, 421]  # xmin xsize
# RANGE_Y = [29, 514]  # ymin ysize
# RANGE_Z = [10, 370]  # zmin zsize

# sub-05
RANGE_X = [90, 382]  # xmin xsize
RANGE_Y = [32, 488]  # ymin ysize
RANGE_Z = [8, 368]  # zmin zsize


# =============================================================================
# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}\n".format(OUTDIR))

# =============================================================================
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
    command1 += "{} {} ".format(RANGE_Z[0], RANGE_Z[1])  # ymin ysize
    command1 += "0 -1 "  # tmin tsize
    # Execute command
    subprocess.run(command1, shell=True, check=True)

print('\n\nFinished.')
