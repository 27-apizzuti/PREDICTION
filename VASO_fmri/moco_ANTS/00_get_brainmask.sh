#!/bin/bash
echo "Brain Mask Creation (AFNI)"
# This script is used to create a 3D brain mask for MOCO. It's not used at the end

# =============================
# Mesoscale MAIN VASO

# SUBJ=sub-01
# SESS=3
# filename_nii=${SUBJ}_sess-0${SESS}_task-vis01_acq-bold_run-01_dir-RO.nii.gz
# path_nii=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD
# path_brainmask=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/brainmask
# # ------------------------------------------------------------------
# # Create output folder
# if [ ! -d ${path_brainmask} ]; then
#   mkdir -p ${path_brainmask};
# fi

# # Execute

# fslmaths ${path_nii}/${filename_nii} -Tmean ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz
# 3dAutomask -prefix ${path_brainmask}/sess_${SESS}_mask_afni.nii.gz -peels 3 -dilate 2 -overwrite ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz

# echo "Brain Mask Creation (FSL BET)"
# bet ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz ${path_brainmask}/sess_${SESS}_mask_bet.nii.gz -m -R -f 0.03

# If it doesn't work use fsl bet
# 3 2
# =============================
# Whole-brain / MAIN
SUBJ=sub-04
SESS=3
filename_nii=${SUBJ}_sess-0${SESS}_task-vis0${SESS}_acq-2depimb2_run-01_dir-AP.nii.gz
path_nii=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/whole_brain
path_brainmask=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/whole_brain/brainmask
# ------------------------------------------------------------------
# Create output folder
if [ ! -d ${path_brainmask} ]; then
  mkdir -p ${path_brainmask};
fi

# Execute

fslmaths ${path_nii}/${filename_nii} -Tmean ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz
3dAutomask -prefix ${path_brainmask}/sess_${SESS}_mask_afni.nii.gz -peels 3 -dilate 2 -overwrite ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz

echo "Brain Mask Creation (FSL BET)"
bet ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz ${path_brainmask}/sess_${SESS}_mask_bet.nii.gz -m -R -f 0.03

# =============================
# # Whole-brain / LOCALIZER
# SUBJ=sub-04
# SESS=2
# filename_nii=${SUBJ}_sess-0${SESS}_task-loc_acq-2depimb2_run-01_dir-AP.nii.gz
# path_nii=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/localizer
# path_brainmask=/mnt/h/PREDICTION/${SUBJ}/VASO_fmri/sess-0${SESS}/derivatives/func/localizer/brainmask
# # ------------------------------------------------------------------
# # Create output folder
# if [ ! -d ${path_brainmask} ]; then
#   mkdir -p ${path_brainmask};
# fi

# # Execute

# fslmaths ${path_nii}/${filename_nii} -Tmean ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz
# 3dAutomask -prefix ${path_brainmask}/sess_${SESS}_mask_afni.nii.gz -peels 3 -dilate 2 -overwrite ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz

# echo "Brain Mask Creation (FSL BET)"
# bet ${path_brainmask}/mean_sess_${SESS}_run1.nii.gz ${path_brainmask}/sess_${SESS}_mask_bet.nii.gz -m -R -f 0.03

