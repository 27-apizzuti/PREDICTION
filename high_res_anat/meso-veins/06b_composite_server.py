"""Average motion corrected (aka registered) echos."""

import os
import numpy as np
import nibabel as nb

NII_NAMES = [
    [
     "/home/ale/PREDICTION_meso-veins/sub-05/01_upsample/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-01_crop_ups2X.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-01_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-01_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-01_crop_ups2X_reg.nii.gz",
    ], [
     "/home/ale/PREDICTION_meso-veins/sub-05/01_upsample/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-02_crop_ups2X.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-02_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-02_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-02_crop_ups2X_reg.nii.gz",
    ], [
     "/home/ale/PREDICTION_meso-veins/sub-05/01_upsample/sub-05_sess-01_acq-me3depi_run-03_dir-notRO_part-mag_echo-03_crop_ups2X.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-02_dir-invRO_part-mag_echo-03_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-01_dir-notRO_part-mag_echo-03_crop_ups2X_reg.nii.gz",
     "/home/ale/PREDICTION_meso-veins/sub-05/04_apply_motion_correction_to_echos/sub-05_sess-01_acq-me3depi_run-04_dir-invRO_part-mag_echo-03_crop_ups2X_reg.nii.gz",
    ]]

OUTDIR = "/home/ale/PREDICTION_meso-veins/sub-05/05_composite"

OUT_NAMES = [
    "sub-04_part-mag_ME3DEPI_crop_echo-1_ups2X_prepped_4runs.nii.gz",
    "sub-04_part-mag_ME3DEPI_crop_echo-2_ups2X_prepped_4runs.nii.gz",
    "sub-04_part-mag_ME3DEPI_crop_echo-3_ups2X_prepped_4runs.nii.gz",
    ]

# =============================================================================
# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}".format(OUTDIR))

# =============================================================================
for j in range(len(NII_NAMES)):
    nr_images = len(NII_NAMES[j])
    print(f" Set: {j+1}/{len(NII_NAMES)} | Image: {1}/{nr_images}")

    # Load 1st file
    nii1 = nb.load(NII_NAMES[j][0])
    data = np.squeeze(nii1.get_fdata())

    # Load other niftis
    for i in range(1, nr_images):
        print(f" Set: {j+1}/{len(NII_NAMES)} | Image: {i+1}/{nr_images}")
        nii2 = nb.load(NII_NAMES[j][i])
        data += np.squeeze(nii2.get_fdata())

    # Average
    data /= nr_images

    # Save
    img = nb.Nifti1Image(data, affine=nii1.affine, header=nii1.header)
    nb.save(img, os.path.join(OUTDIR, "{}".format(OUT_NAMES[j])))

print('Finished.')
