"""Read BrainVoyager FMR file format and create nifti"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import glob

# =============================================================================
RUNS = ["/mnt/e/VASO_TEST-01_23052025/nifti/run-02/sub-01_acq-bold_run-2_dir-OR_3DMCTS_THPGLMF3c.fmr",
"/mnt/e/VASO_TEST-01_23052025/nifti/run-03/sub-01_acq-bold_run-3_dir-RO_3DMCTS_THPGLMF3c.fmr",
"/mnt/e/VASO_TEST-01_23052025/nifti/run-04/sub-01_acq-bold_run-4_dir-OR_3DMCTS_THPGLMF3c.fmr",
"/mnt/e/VASO_TEST-01_23052025/nifti/run-05/sub-01_acq-bold_run-5_dir-RO_3DMCTS_THPGLMF3c.fmr"]

REF_NIFTI = "/mnt/e/VASO_TEST-01_23052025/nifti/run-02/sub-01_acq-bold_run-2_dir-OR.nii.gz"

nii = nb.load(REF_NIFTI)
nii_data = np.asarray(nii.dataobj)
dims = np.shape(nii_data)
new_nifti = np.zeros(dims)

for i, fmr_run in enumerate(RUNS):

    PATH_OUT = "/mnt/e/VASO_TEST-01_23052025/nifti/run-0{}".format(i+2)
    
    # Read  FMR
    print(fmr_run)

    basename = fmr_run.split(os.extsep, 1)[0]
    filename = basename.split('/')[-1]
    outname1 = os.path.join(PATH_OUT, "{}_reference_bvbabel.nii.gz".format(filename))
    outname2 = "/mnt/e/VASO_TEST-01_23052025/nifti/sub-01_acq-bold_run-AVERAGE_dir-RO_3DMCTS_THPGLMF3c.nii.gz"

    # Load FMR
    print('Read {}'.format(fmr_run))
    header, datafmr = bvbabel.fmr.read_fmr(fmr_run, rearrange_data_axes=False)
    
    nslices = header['NrOfSlices']
    nvol = header['NrOfVolumes']
    resY = header['ResolutionY']
    resX = header['ResolutionX']
    datafmr = np.transpose(datafmr, (3, 2, 0, 1))
    datafmr=datafmr[:, :, :, :]
    if i ==0:
        new_nifti = np.zeros(np.shape(datafmr))
    else:

        new_nifti += datafmr

    # Save first volume as NIFTI
    print('Save reference nifti')

    datafmr1 = datafmr[..., 0]
    img = nb.Nifti1Image(datafmr1, affine=nii.affine, header=nii.header)
    nb.save(img, outname1)

# Save averaged time course
new_nifti = new_nifti / len(RUNS)

print('Save AVERAGE time course nifti')
img = nb.Nifti1Image(new_nifti, affine=nii.affine, header=nii.header)
nb.save(img, outname2)

# -----------------------------------------------------------------------------
# Create FMR
dims = new_nifti.shape
voxdims = [nii.header["pixdim"][1],
               nii.header["pixdim"][2],
               nii.header["pixdim"][3]]
TR = 3688    # ms

fmr_header, _ = bvbabel.fmr.create_fmr()

# Update headers
fmr_header["NrOfVolumes"] = dims[3]
fmr_header["NrOfSlices"] = dims[2]
fmr_header["NrOfSkippedVolumes"] = 0
fmr_header["Prefix"] = "bvbabel"
fmr_header["DataType"] = 2  # 1: 2-byte int; 2: 4-byte float 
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

print("\n" + "="*79 + "\nFMR HEADER\n" + "="*79)
# pprint.pprint(fmr_header)

# Save
basename = outname2.split(os.extsep, 1)[0]
outname3 = "{}_bvbabel_float32.fmr".format(basename)
bvbabel.fmr.write_fmr(outname3, fmr_header, new_nifti)



print("Finished.")
