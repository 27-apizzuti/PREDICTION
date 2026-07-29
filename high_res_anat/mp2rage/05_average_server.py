"""Average images."""

import os
import numpy as np
import nibabel as nb

OUTDIR = "/home/ale/PREDICTION_meso-veins/sub-04/T1/05_average"

# -----------------------------------------------------------------------------

NII_NAMES = [
    "/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-uni_part-mag_crop_ups2X.nii.gz",
    "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
    "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
    "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
    "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-uni_part-mag_crop_ups2X_reg.nii.gz"

    ]

OUT_NAME = "sub-04_sess-01_acq-mp2rage_hr_uni_crop_ups2X_avg"

print("MP2RAGE Step 05: Average.")

# Output directory
if not os.path.exists(OUTDIR):
    os.makedirs(OUTDIR)
print("  Output directory: {}".format(OUTDIR))

# -----------------------------------------------------------------------------

# Load first file
nii = nb.load(NII_NAMES[0])
data = np.squeeze(nii.get_fdata()) * 0
for i in NII_NAMES:
    nii = nb.load(i)
    data += np.squeeze(nii.get_fdata())
print("  Nr nifti files:{}".format(len(NII_NAMES)))
data /= len(NII_NAMES)

# Save
img = nb.Nifti1Image(data, affine=nii.affine, header=nii.header)
nb.save(img, os.path.join(OUTDIR, "{}.nii.gz".format(OUT_NAME)))

print('Finished.')

# # Just being lazy here
# # =============================================================================

# NII_NAMES = [
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-T1_part-mag_crop_ups2X.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-T1_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-T1_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-T1_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-T1_part-mag_crop_ups2X_reg.nii.gz"

#     ]

# OUT_NAME = "sub-04_sess-01_acq-mp2rage_hr_T1_crop_ups2X_avg"

# # =============================================================================
# print("MP2RAGE Step 05: Average.")

# # Output directory
# if not os.path.exists(OUTDIR):
#     os.makedirs(OUTDIR)
# print("  Output directory: {}".format(OUTDIR))

# # -----------------------------------------------------------------------------

# # Load first file
# nii = nb.load(NII_NAMES[0])
# data = np.squeeze(nii.get_fdata()) * 0
# for i in NII_NAMES:
#     nii = nb.load(i)
#     data += np.squeeze(nii.get_fdata())
# print("  Nr nifti files:{}".format(len(NII_NAMES)))
# data /= len(NII_NAMES)

# # Save
# img = nb.Nifti1Image(data, affine=nii.affine, header=nii.header)
# nb.save(img, os.path.join(OUTDIR, "{}.nii.gz".format(OUT_NAME)))

# print('Finished.')


# # Just being lazy here
# # =============================================================================

# NII_NAMES = [
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-inv2_part-mag_crop_ups2X.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-inv2_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-inv2_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-inv2_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-inv2_part-mag_crop_ups2X_reg.nii.gz"

#     ]

# OUT_NAME = "sub-04_sess-01_acq-mp2rage_hr_inv2_crop_ups2X_avg"

# # =============================================================================
# print("MP2RAGE Step 05: Average.")

# # Output directory
# if not os.path.exists(OUTDIR):
#     os.makedirs(OUTDIR)
# print("  Output directory: {}".format(OUTDIR))

# # -----------------------------------------------------------------------------

# # Load first file
# nii = nb.load(NII_NAMES[0])
# data = np.squeeze(nii.get_fdata()) * 0
# for i in NII_NAMES:
#     nii = nb.load(i)
#     data += np.squeeze(nii.get_fdata())
# print("  Nr nifti files:{}".format(len(NII_NAMES)))
# data /= len(NII_NAMES)

# # Save
# img = nb.Nifti1Image(data, affine=nii.affine, header=nii.header)
# nb.save(img, os.path.join(OUTDIR, "{}.nii.gz".format(OUT_NAME)))

# print('Finished.')


# # Just being lazy here
# # =============================================================================

# NII_NAMES = [
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/02_upsample/sub-04_sess-01_acq-mp2rage_hr_run-01_dir-uni_part-mag_crop_ups2X.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-02_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-03_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-04_dir-uni_part-mag_crop_ups2X_reg.nii.gz",
#     "/home/ale/PREDICTION_meso-veins/sub-04/T1/04_apply_reg/sub-04_sess-01_acq-mp2rage_hr_run-05_dir-uni_part-mag_crop_ups2X_reg.nii.gz"

#     ]

# OUT_NAME = "sub-04_sess-01_acq-mp2rage_hr_uni_crop_ups2X_avg"

# # =============================================================================
# print("MP2RAGE Step 05: Average.")

# # Output directory
# if not os.path.exists(OUTDIR):
#     os.makedirs(OUTDIR)
# print("  Output directory: {}".format(OUTDIR))

# # -----------------------------------------------------------------------------

# # Load first file
# nii = nb.load(NII_NAMES[0])
# data = np.squeeze(nii.get_fdata()) * 0
# for i in NII_NAMES:
#     nii = nb.load(i)
#     data += np.squeeze(nii.get_fdata())
# print("  Nr nifti files:{}".format(len(NII_NAMES)))
# data /= len(NII_NAMES)

# # Save
# img = nb.Nifti1Image(data, affine=nii.affine, header=nii.header)
# nb.save(img, os.path.join(OUTDIR, "{}.nii.gz".format(OUT_NAME)))

# print('Finished.')
