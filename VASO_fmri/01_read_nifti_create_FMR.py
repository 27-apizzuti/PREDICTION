"""Read Nifti write BrainVoyager FMR (functional MR timeseries) files."""
import os
import bvbabel
import nibabel as nb
import numpy as np
import pprint
import glob

# =============================================================================
SUBJ = ['sub-04'] # ['sub-01', 'sub-02', 'sub-03', 'sub-04']
SESS = ['01', '02', '03']
CONTRAST = ['BOLD']
SUFFIX = "bvbabel"
RUNS = [0, 1, 2, 3, 4, 5]

# =============================================================================
for su in SUBJ:
    for se in SESS:
        for contr in CONTRAST:
            
            PATH_IN = "/mnt/h/PREDICTION/{}/VASO_fmri/sess-{}/derivatives/func/{}/moco/sess-{}/singleRun".format(su, se, contr, se)
            print(PATH_IN)
            FILES = []
            for run in RUNS:
                if contr in ['localizer', 'whole_brain']:
                    filename = glob.glob(os.path.join(PATH_IN, 'run-{}'.format(run), '*_warped.nii.gz'))
                else:

                    filename = glob.glob(os.path.join(PATH_IN, 'run-{}'.format(run), '*_moco.nii.gz'))


                FILES.append(filename[0])

            for j, FILE in enumerate(FILES):

                # Load Nifti
                nii = nb.load(FILE)
                nii_data = np.asarray(nii.dataobj)

                print('Converting {}'.format(FILE))

                # -----------------------------------------------------------------------------
                # Extract nifti header information
                dims = nii_data.shape
                voxdims = [nii.header["pixdim"][1],
                           nii.header["pixdim"][2],
                           nii.header["pixdim"][3]]

                if contr in ['localizer', 'whole_brain']:
                    TR = 1000
                else:
                    TR = 3688    # ms // CHECK TR in the protocol file 
                

                # -----------------------------------------------------------------------------
                # Create FMR
                fmr_header, _ = bvbabel.fmr.create_fmr()

                # Update headers
                fmr_header["NrOfVolumes"] = dims[3]
                fmr_header["NrOfSlices"] = dims[2]
                fmr_header["NrOfSkippedVolumes"] = 0
                fmr_header["Prefix"] = "bvbabel"
                fmr_header["DataType"] = 2  # 1: 2-byte int; 2:4-byte float 
                fmr_header["TR"] = TR
                fmr_header["InterSliceTime"] = 1  # << Not written in some niftis
                fmr_header["TimeResolutionVerified"] = 1
                fmr_header["TE"] = 10  # << Not written in some niftis
                fmr_header["SliceAcquisitionOrder"] = 5  # << Not written in some niftis
                fmr_header["ResolutionX"] = dims[0]
                fmr_header["ResolutionY"] = dims[1]
                fmr_header["ImageIndex"] = 0
                fmr_header["LayoutNColumns"] = int(np.floor(np.sqrt(fmr_header["NrOfSlices"])))
                fmr_header["LayoutNRows"] = int(np.ceil(np.sqrt(fmr_header["NrOfSlices"])))
                fmr_header["InplaneResolutionX"] = voxdims[0]
                fmr_header["InplaneResolutionY"] = voxdims[1]
                fmr_header["SliceThickness"] = voxdims[2]
                fmr_header["SliceGap"] = 0

                # Save
                basename = FILE.split(os.extsep, 1)[0]
                outname = "{}_{}_float32.fmr".format(basename, SUFFIX)
                bvbabel.fmr.write_fmr(outname, fmr_header, nii_data)

print("Finished.")
