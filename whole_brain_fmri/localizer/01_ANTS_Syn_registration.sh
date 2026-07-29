#!/bin/bash
# Non Linear Coregistration (Syn, by ANTs)
#
# Input files: 1. Target, 2. Source 3. initial_matrix_ITK.txt (manual+rigid+affine, by ITK-SNAP) 4. mask.nii around ROI
# # No mask option used for P04 and P03, P02
echo "I expect 2 filed: target file (e.g. high-res T1w from VASO) and a moving (or source) file"
echo " Co-registration-part II: Source to Target ----> Syn [ANTs]"

ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=8
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS

# # Define input
# fslmaths /mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/localizer/moco/sess-03/singleRun/run-0/sub-01_sess-03_task-loc_acq-2depimb2_run-01_dir-AP_warped.nii.gz -Tmean /mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/localizer/moco/sess-03/singleRun/run-0/sub-01_sess-03_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz
# fslmaths /mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/whole_brain/topup/sub-01_sess-03_AP_undist.nii.gz -Tmean /mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/whole_brain/topup/sub-01_sess-03_AP_undist_Tmean.nii.gz

# SUBJ=01

# PATH_OUT=/mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/localizer/topup

# if [ ! -d ${PATH_OUT} ]; then
#   mkdir -p ${PATH_OUT};
# fi


# myTarget=/mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/whole_brain/topup/sub-01_sess-03_AP_undist_Tmean.nii.gz
# myMask=/mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/whole_brain/brainmask/sess_3_mask_afni.nii.gz

# myMoving=/mnt/h/PREDICTION/sub-01/VASO_fmri/sess-03/derivatives/func/localizer/moco/sess-03/singleRun/run-0/sub-01_sess-03_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz

# PREFIX=sub-${SUBJ}_loc_sess-03

# # Coregistration done in 2 steps
# echo "*****************************************"
# echo "************* starting with ANTS ********"
# echo "*****************************************"
# antsRegistration \
# --verbose 1 \
# --dimensionality 3 \
# --float 1 \
# --output [${PATH_OUT}/${PREFIX}_registered_,${PATH_OUT}/${PREFIX}_registered_Warped.nii.gz,${PATH_OUT}/${PREFIX}_registered_InverseWarped.nii.gz] \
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
# --x ${myMask} \
# --metric CC[${myTarget},${myMoving},1,2] \
# --convergence [500x100,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox


# antsApplyTransforms -d 3 -i ${myMoving} \
# -o $PATH_OUT/${PREFIX}_warped.nii.gz -r ${myTarget} -t ${PATH_OUT}/${PREFIX}_registered_1Warp.nii.gz -t ${PATH_OUT}/${PREFIX}_registered_0GenericAffine.mat

# # ---------------------------

# fslmaths /mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/localizer/moco/sess-01/singleRun/run-0/sub-02_sess-01_task-loc_acq-2depimb2_run-01_dir-AP_warped.nii.gz -Tmean /mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/localizer/moco/sess-01/singleRun/run-0/sub-02_sess-01_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz
# fslmaths /mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/whole_brain/topup/sub-02_sess-01_AP_undist.nii.gz -Tmean /mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/whole_brain/topup/sub-02_sess-01_AP_undist_Tmean.nii.gz

# # Define input
# SUBJ=02

# PATH_OUT=/mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/localizer/topup

# if [ ! -d ${PATH_OUT} ]; then
#   mkdir -p ${PATH_OUT};
# fi


# myTarget=/mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/whole_brain/topup/sub-02_sess-01_AP_undist_Tmean.nii.gz
# myMask=/mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/whole_brain/brainmask/sess_1_mask_afni.nii.gz

# myMoving=/mnt/h/PREDICTION/sub-02/VASO_fmri/sess-01/derivatives/func/localizer/moco/sess-01/singleRun/run-0/sub-02_sess-01_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz

# PREFIX=sub-${SUBJ}_loc_sess-01

# # Coregistration done in 2 steps
# echo "*****************************************"
# echo "************* starting with ANTS ********"
# echo "*****************************************"
# antsRegistration \
# --verbose 1 \
# --dimensionality 3 \
# --float 1 \
# --output [${PATH_OUT}/${PREFIX}_registered_,${PATH_OUT}/${PREFIX}_registered_Warped.nii.gz,${PATH_OUT}/${PREFIX}_registered_InverseWarped.nii.gz] \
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
# --x ${myMask} \
# --metric CC[${myTarget},${myMoving},1,2] \
# --convergence [500x100,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox


# antsApplyTransforms -d 3 -i ${myMoving} \
# -o $PATH_OUT/${PREFIX}_warped.nii.gz -r ${myTarget} -t ${PATH_OUT}/${PREFIX}_registered_1Warp.nii.gz -t ${PATH_OUT}/${PREFIX}_registered_0GenericAffine.mat

# # ---------------------------


# fslmaths /mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-03_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped.nii.gz -Tmean /mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-03_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz
# fslmaths /mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-03_sess-02_AP_undist.nii.gz -Tmean /mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-03_sess-02_AP_undist_Tmean.nii.gz

# # Define input
# SUBJ=03

# PATH_OUT=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/localizer/topup

# if [ ! -d ${PATH_OUT} ]; then
#   mkdir -p ${PATH_OUT};
# fi


# myTarget=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-03_sess-02_AP_undist_Tmean.nii.gz
# myMask=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/whole_brain/brainmask/sess_2_mask_afni.nii.gz

# myMoving=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-03_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz

# PREFIX=sub-${SUBJ}_loc_sess-02

# # Coregistration done in 2 steps
# echo "*****************************************"
# echo "************* starting with ANTS ********"
# echo "*****************************************"
# antsRegistration \
# --verbose 1 \
# --dimensionality 3 \
# --float 1 \
# --output [${PATH_OUT}/${PREFIX}_registered_,${PATH_OUT}/${PREFIX}_registered_Warped.nii.gz,${PATH_OUT}/${PREFIX}_registered_InverseWarped.nii.gz] \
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
# --x ${myMask} \
# --metric CC[${myTarget},${myMoving},1,2] \
# --convergence [500x100,1e-6,10] \
# --shrink-factors 2x1 \
# --smoothing-sigmas 1x0vox


# antsApplyTransforms -d 3 -i ${myMoving} \
# -o $PATH_OUT/${PREFIX}_warped.nii.gz -r ${myTarget} -t ${PATH_OUT}/${PREFIX}_registered_1Warp.nii.gz -t ${PATH_OUT}/${PREFIX}_registered_0GenericAffine.mat

# # ---------------------------


fslmaths /mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-04_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped.nii.gz -Tmean /mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-04_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz
fslmaths /mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-04_sess-02_AP_undist.nii.gz -Tmean /mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-04_sess-02_AP_undist_Tmean.nii.gz

# Define input
SUBJ=04

PATH_OUT=/mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/localizer/topup

if [ ! -d ${PATH_OUT} ]; then
  mkdir -p ${PATH_OUT};
fi


myTarget=/mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/whole_brain/topup/sub-04_sess-02_AP_undist_Tmean.nii.gz
myMask=/mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/whole_brain/brainmask/sess_2_mask_afni.nii.gz

myMoving=/mnt/h/PREDICTION/sub-04/VASO_fmri/sess-02/derivatives/func/localizer/moco/sess-02/singleRun/run-0/sub-04_sess-02_task-loc_acq-2depimb2_run-01_dir-AP_warped_Tmean.nii.gz

PREFIX=sub-${SUBJ}_loc_sess-02

# Coregistration done in 2 steps
echo "*****************************************"
echo "************* starting with ANTS ********"
echo "*****************************************"
antsRegistration \
--verbose 1 \
--dimensionality 3 \
--float 1 \
--output [${PATH_OUT}/${PREFIX}_registered_,${PATH_OUT}/${PREFIX}_registered_Warped.nii.gz,${PATH_OUT}/${PREFIX}_registered_InverseWarped.nii.gz] \
--interpolation BSpline[5] \
--use-histogram-matching 0 \
--winsorize-image-intensities [0.005,0.995] \
--transform Rigid[0.05] \
--metric MI[${myTarget},${myMoving},0.7,32,Regular,0.1] \
--convergence [1000x500,1e-6,10] \
--shrink-factors 2x1 \
--smoothing-sigmas 1x0vox \
--transform Affine[0.1] \
--metric MI[${myTarget},${myMoving},0.7,32,Regular,0.1] \
--convergence [1000x500,1e-6,10] \
--shrink-factors 2x1 \
--smoothing-sigmas 1x0vox \
--transform SyN[0.1,2,0] \
--x ${myMask} \
--metric CC[${myTarget},${myMoving},1,2] \
--convergence [500x100,1e-6,10] \
--shrink-factors 2x1 \
--smoothing-sigmas 1x0vox


antsApplyTransforms -d 3 -i ${myMoving} \
-o $PATH_OUT/${PREFIX}_warped.nii.gz -r ${myTarget} -t ${PATH_OUT}/${PREFIX}_registered_1Warp.nii.gz -t ${PATH_OUT}/${PREFIX}_registered_0GenericAffine.mat
