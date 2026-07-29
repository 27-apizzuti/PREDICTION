"""Register each run to one reference run."""

import os
import subprocess
import numpy as np
import nibabel as nb

# =============================================================================
NII_NAMES = [
    '/home/ale/PREDICTION_meso-veins/sub-03/T1/05_average/sub-03_sess-01_acq-mp2rage_hr_inv2_crop_ups2X_avg.nii.gz',
    '/home/ale/PREDICTION_meso-veins/sub-03/T1/05_average/sub-03_sess-01_acq-mp2rage_hr_uni_crop_ups2X_avg.nii.gz',
    '/home/ale/PREDICTION_meso-veins/sub-03/T1/05_average/sub-03_sess-01_acq-mp2rage_hr_T1_crop_ups2X_avg.nii.gz',
    ]

NII_TARGET = "/home/ale/PREDICTION_meso-veins/sub-03/T1/05_average/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_crop.nii.gz"

# Use ITK-SNAP manually to find the best registration
AFFINE = "/home/ale/PREDICTION_meso-veins/sub-03/T1/05_average/initial.txt"

OUTDIR = "/home/ale/PREDICTION_meso-veins/sub-03/T1/06_register_to_T2s"

# =============================================================================
print("Step_07: Apply registration from T1 to T2s space")

# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}\n".format(OUTDIR))

# -------------------------------------------------------------------------
# Apply affine transformation matrix
# -------------------------------------------------------------------------
for i in range(0, len(NII_NAMES)):
    # Prepare inputs
    in_moving = NII_NAMES[i]
    in_affine = AFFINE

    # Prepare output
    basename, ext = in_moving.split(os.extsep, 1)
    basename = os.path.basename(basename)
    print(basename)
    out_moving = os.path.join(OUTDIR, "{}_reg.nii.gz".format(basename))

    command2 = "/home/ale/greedy/greedy "
    command2 += "-d 3 "
    command2 += "-rf {} ".format(NII_TARGET)  # reference
    command2 += "-ri LINEAR "
    command2 += "-rm {} {} ".format(in_moving, out_moving)  # moving resliced
    command2 += "-r {} ".format(in_affine)
    print("{}\n".format(command2))

    # Execute command
    subprocess.run(command2, shell=True)

    # Substitude header with target nifti
    nii_target = nb.load(NII_TARGET)
    nii_moving = nb.load(out_moving)
    nii_out = nb.Nifti1Image(nii_moving.get_fdata(), header=nii_target.header,
                             affine=nii_target.affine)
    nb.save(nii_out, out_moving)

print('\n\nFinished.')
