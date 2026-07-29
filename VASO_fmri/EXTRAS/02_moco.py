# Run in BrainVoyager 24.0.0
# Motion Correction
import os
import glob
# =============================================================================
RUNS = [
"E:\\VASO_TEST-01_23052025\\nifti\\run-03\\sub-01_acq-bold_run-3_dir-RO.nii.gz",
"E:\\VASO_TEST-01_23052025\\nifti\\run-04\\sub-01_acq-bold_run-4_dir-OR.nii.gz",
"E:\\VASO_TEST-01_23052025\\nifti\\run-05\\sub-01_acq-bold_run-5_dir-RO.nii.gz"]
HPF_CUTOFF = 3
# =============================================================================
print(RUNS)

for i, run in enumerate(RUNS):

    docFMR = bv.open(run)
    #docFMR.close()
    docFMR = bv.open(run)
    MOCO_REF_VOL = "E:\\VASO_TEST-01_23052025\\nifti\\run-02\\sub-01_acq-bold_run-2_dir-OR.fmr"

    print('Start correcting motion for {}'.format(run))

    # Motion Correction // sinc interpolation
    print("Ref. volume: {}".format(MOCO_REF_VOL))
    docFMR.correct_motion_to_run_ext(MOCO_REF_VOL, 0, 2, 1, 100, 1, 1)
    Fnme_newFMR = docFMR.preprocessed_fmr_name
    docFMR.close()
    print('Done with correcting motion'.format(run))

    # High-pass filtering // 3 as default
    docFMR=bv.open(Fnme_newFMR)
    docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
    docFMR.close()

# =============================================================================

RUNS = ["E:\\VASO_TEST-01_23052025\\nifti\\run-02\\sub-01_acq-nulled_run-2_dir-OR.nii.gz",
"E:\\VASO_TEST-01_23052025\\nifti\\run-03\\sub-01_acq-nulled_run-3_dir-RO.nii.gz",
"E:\\VASO_TEST-01_23052025\\nifti\\run-04\\sub-01_acq-nulled_run-4_dir-OR.nii.gz",
"E:\\VASO_TEST-01_23052025\\nifti\\run-05\\sub-01_acq-nulled_run-5_dir-RO.nii.gz"]
HPF_CUTOFF = 3
# =============================================================================


for i, run in enumerate(RUNS):

    docFMR = bv.open(run)
    #docFMR.close()
    docFMR = bv.open(run)
    MOCO_REF_VOL = "E:\\VASO_TEST-01_23052025\\nifti\\run-02\\sub-01_acq-nulled_run-2_dir-OR.fmr"

    print('Start correcting motion for {}'.format(run))

    # Motion Correction // sinc interpolation
    print("Ref. volume: {}".format(MOCO_REF_VOL))
    docFMR.correct_motion_to_run_ext(MOCO_REF_VOL, 0, 2, 1, 100, 1, 1)
    Fnme_newFMR = docFMR.preprocessed_fmr_name
    docFMR.close()
    print('Done with correcting motion'.format(run))

    # High-pass filtering // 3 as default
    docFMR=bv.open(Fnme_newFMR)
    docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
    docFMR.close()
