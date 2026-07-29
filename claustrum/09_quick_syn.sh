#!/bin/bash
# Non Linear Coregistration (Syn, by ANTs)
#
# Input files: 1. Target, 2. Source 3. initial_matrix_ITK.txt (manual+rigid+affine, by ITK-SNAP) 4. mask.nii around ROI
# # No mask option used for P04 and P03, P02
# echo "I expect 2 filed: target file (e.g. high-res T1w from VASO) and a moving (or source) file"
# echo " Co-registration-part II: Source to Target ----> Syn [ANTs]"

# ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=8
# export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS

# myTarget=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/sub-01_task-fcla_acq-2depimb2_run-01_SCSTBL_3DMCTS_THPGLMF3c_fix_vols_vols-avg.nii.gz
# myMoving=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_crop.nii.gz
# myMatrix=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/mesoveins_to_fmri.txt
# PATH_OUT=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/

# # mask=/mnt/f/DOM_10p5_NORDIC-Offline/derivatives/fromRainer/sess_1_mask_afni_manual_edit_final.nii.gz
# MOD=sub-01

# Coregistration done in 2 steps
# echo "*****************************************"
# echo "************* starting with ANTS ********"
# echo "*****************************************"
# antsRegistration \
# --verbose 1 \
# --dimensionality 3 \
# --float 1 \
# --output [${PATH_OUT}/registered_,${PATH_OUT}/registered_Warped.nii.gz,${PATH_OUT}/registered_InverseWarped.nii.gz] \
# --interpolation BSpline[5] \
# --use-histogram-matching 0 \
# --winsorize-image-intensities [0.005,0.995] \
# --transform Rigid[0.05] \
# --metric MI[${myTarget},${myMoving},0.7,32,Regular,0.1] \
# --convergence [1000x500,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox \
# --transform Affine[0.1] \
# --metric MI[${myTarget},${myMoving},0.7,32,Regular,0.1] \
# --convergence [1000x500,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox \
# --transform SyN[0.1,2,0] \
# --metric CC[${myTarget},${myMoving},1,2] \
# --convergence [500x100,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox \
# --initial-moving-transform ${myMatrix} \

# # Apply trx
# antsApplyTransforms -d 3 -i ${myMoving} \
# -o $PATH_OUT/func_warped_anat.nii.gz -r ${myTarget} -t ${PATH_OUT}/registered_1Warp.nii.gz -t ${PATH_OUT}/registered_0GenericAffine.mat

# -------------------------- To the WHOLE-BRAIN anat ------------------------
myMoving=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/stats_9runs_block_bvbabel.nii.gz
myTarget=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_crop.nii.gz
outname=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn/stats_9runs_block_bvbabel_registered_SYN.nii.gz

PATH_OUT=/mnt/e/PREDICTION/sub-01/sess-01/derivatives/syn

# # Apply trx
antsApplyTransforms -d 3 -i ${myMoving} \
-o $outname -r ${myTarget} -t ${PATH_OUT}/registered_1InverseWarp.nii.gz -t [ ${PATH_OUT}/registered_0GenericAffine.mat, 1]
