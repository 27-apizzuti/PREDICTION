#!/bin/bash
# Non Linear Coregistration (Syn, by ANTs)
#
# Input files: 1. Target, 2. Source 3. initial_matrix_ITK.txt (manual+rigid+affine, by ITK-SNAP) 4. mask.nii around ROI
# # No mask option used for P04 and P03, P02
echo "I expect 2 filed: target file (e.g. high-res T1w from VASO) and a moving (or source) file"
echo " Co-registration-part II: Source to Target ----> Syn [ANTs]"

ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=8
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS

# Define input
SUB=04
SESS=3
RUN_TARG=0
RUN_MOV=3
MOD=BOLD

PATH_OUT=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/acrossRuns/run-${RUN_MOV}/warped/Syn

if [ ! -d ${PATH_OUT} ]; then
  mkdir -p ${PATH_OUT};
fi


myTarget=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_TARG}/sub-04_sess-03_task-vis01_acq-bold_run-01_dir-RO_warped_Tmean.nii.gz
myMask=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/brainmask/sess_${SESS}_mask_afni.nii.gz

myMoving=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_MOV}/sub-04_sess-03_task-vis01_acq-bold_run-04_dir-OR_warped_Tmean.nii.gz
# myMatrix=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/BOLD/moco/sess-02/acrossRuns/run-4/affine/0GenericAffine.mat

PREFIX=sub-${SUB}_${MOD}_run-${RUN_MOV}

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

# --------------------------
# Define input
SUB=04
SESS=3
RUN_TARG=0
RUN_MOV=4
MOD=BOLD

PATH_OUT=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/acrossRuns/run-${RUN_MOV}/warped/Syn

if [ ! -d ${PATH_OUT} ]; then
  mkdir -p ${PATH_OUT};
fi


myTarget=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_TARG}/sub-04_sess-03_task-vis01_acq-bold_run-01_dir-RO_warped_Tmean.nii.gz
myMask=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/brainmask/sess_${SESS}_mask_afni.nii.gz

myMoving=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_MOV}/sub-04_sess-03_task-vis03_acq-bold_run-05_dir-OR_warped_Tmean.nii.gz
# myMatrix=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/BOLD/moco/sess-02/acrossRuns/run-4/affine/0GenericAffine.mat

PREFIX=sub-${SUB}_${MOD}_run-${RUN_MOV}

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



# --------------------------
# Define input
SUB=04
SESS=3
RUN_TARG=0
RUN_MOV=5
MOD=BOLD

PATH_OUT=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/acrossRuns/run-${RUN_MOV}/warped/Syn

if [ ! -d ${PATH_OUT} ]; then
  mkdir -p ${PATH_OUT};
fi


myTarget=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_TARG}/sub-04_sess-03_task-vis01_acq-bold_run-01_dir-RO_warped_Tmean.nii.gz
myMask=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/brainmask/sess_${SESS}_mask_afni.nii.gz

myMoving=/mnt/h/PREDICTION/sub-${SUB}/VASO_fmri/sess-0${SESS}/derivatives/func/BOLD/moco/sess-0${SESS}/singleRun/run-${RUN_MOV}/sub-04_sess-03_task-vis02_acq-bold_run-06_dir-OR_warped_Tmean.nii.gz
# myMatrix=/mnt/h/PREDICTION/sub-03/VASO_fmri/sess-02/derivatives/func/BOLD/moco/sess-02/acrossRuns/run-4/affine/0GenericAffine.mat

PREFIX=sub-${SUB}_${MOD}_run-${RUN_MOV}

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

