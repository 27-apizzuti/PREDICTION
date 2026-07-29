"""Apply registration."""

import os
import subprocess
import numpy as np
import nibabel as nb

# =============================================================================
NII_NAMES = [
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-uni_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-uni_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-uni_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-uni_part-mag_crop_ups2X.nii.gz',

    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv1_part-mag_crop_ups2X.nii.gz',

    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-T1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-T1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-T1_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-T1_part-mag_crop_ups2X.nii.gz',

    '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X.nii.gz',
    # '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X.nii.gz'

    ]

AFFINES = [
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X_affine.mat",

    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X_affine.mat",

    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X_affine.mat",

    "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X_affine.mat",
    # "/home/ale/PREDICTION_meso-veins/sub-04/T1/03_motion_correct/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X_affine.mat",

]

REFERENCE = '/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-inv2_part-mag_crop_ups2X.nii.gz'


OUTDIR = "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg"

# =============================================================================
print("MP2RAGE Step 04: Apply registration to UNI images.")

# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}\n".format(OUTDIR))

for i in range(0, len(NII_NAMES)):
    # -------------------------------------------------------------------------
    # Apply affine transformation matrix
    # -------------------------------------------------------------------------
    # Prepare inputs
    in_moving = NII_NAMES[i]
    affine = AFFINES[i]

    # Prepare output
    basename, ext = in_moving.split(os.extsep, 1)
    basename = os.path.basename(basename)
    print(basename)
    out_moving = os.path.join(OUTDIR, "{}_reg.nii.gz".format(basename))

    command = "/home/ale/greedy/greedy "
    command += "-d 3 "
    command += "-rf {} ".format(REFERENCE)  # reference
    command += "-ri LINEAR "  # No other better options than linear
    command += "-rm {} {} ".format(in_moving, out_moving)  # moving resliced
    command += "-r {} ".format(affine)

    # Execute command
    subprocess.run(command, shell=True)

print('\n\nFinished.')
