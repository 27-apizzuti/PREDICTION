"""
Created on Wed Aug 22

This function does rigid motion with ANTS.
It calls the following function:
    my_create_moco_folders.py
    my_ants_affine_to_distance.py


Run separately for Nulled and Not-nulled
e.g. path_out = 'MOCO/S1/single_run/runX'
Create output folder with subfolders.

Output:
    Folder structure:
        -orig (.nii.gz)
        -warped (.nii.gz)
        -matrix (.mat)
        -motion_traces (.csv)
    4D warped (.nii.gz)
    plot motion traces (.png)
    Frame-wise displacement (based on: https://github.com/ANTsX/ANTsPy/blob/c3986e269f5c6430922665a9c37930d454b44beb/ants/registration/interface.py#L846-L852)


@author: apizz
"""

import ants
import numpy as np
import nibabel as nb
import pandas as pd
import itertools
import nipype.interfaces.fsl as fsl
from my_create_moco_folders import *
from my_ants_affine_to_distance import *

def my_ants_rigid_motion_correction(path_out, path_mask, path_reference, path_moving4D):

    filename = path_moving4D.split('/')[-1]
    basename = filename.split(os.extsep, 1)[0]

    # // Create output folder structure
    print('...Create output folders')
    my_create_moco_folders(path_out)

    # // Loading files
    ma = nb.load(path_mask)
    mask_nifti = np.asarray(ma.dataobj)
    mask = ants.image_read(path_mask)
    reference = ants.image_read(path_reference)
    nii = nb.load(path_moving4D)
    mov = np.asarray(nii.dataobj)
    print('...Loading done correctly')
    
    if len(np.shape(mov)) > 3:    # This is a 4D nifti, time series case
        print(len(np.shape(mov)))
        VOLS = np.shape(mov)[-1]

        # Define coordinates for FD
        coord = np.argwhere(mask_nifti > 0)  # (n. of voxels, 3 coordinates)
        x = coord[:, 0]
        y = coord[:, 1]
        z = coord[:, 2]
        d = {'x': x.transpose(), 'y': y.transpose(), 'z': z.transpose()}
        pts = pd.DataFrame(data=d)

        # Initiate output
        S_Tr = []; S_Rt = []
        Tr = []; Rt = []; 
        data_warped = np.zeros(np.shape(mov));
        PTW = []
        
        for itervol in range(0, VOLS):
            print('Volume {}'.format(itervol))
            myvol = mov[..., itervol]

            # Save individual volumes: this step is needed since ANTS registration input must be both ANTs object.
            img = nb.Nifti1Image(myvol, header=nii.header, affine=nii.affine)
            nb.save(img, os.path.join(path_out, 'orig', '{}_vol_{}.nii.gz'.format(basename, itervol)))
            print('...Save {} in {}'.format('{}_vol_{}.nii.gz'.format(basename, itervol), os.path.join(path_out, 'orig')))
            moving = ants.image_read(os.path.join(path_out, 'orig', '{}_vol_{}.nii.gz'.format(basename, itervol)))

            print('...Find trasformation matrix for {}, vol {}'.format(basename, itervol))
            mytx = ants.registration(fixed=reference, moving=moving, type_of_transform ='Rigid', mask=mask)
            print('...Save transformation matrix')
            os.system(f"cp {mytx['fwdtransforms'][0]} {path_out}/affine/{basename}_vol_{itervol}_affine.mat")

            # // Find motion regressors (Tx, Ty, Tz [mm]; Rx, Ry, Rz [rad])
            localtxp = ants.read_transform(os.path.join(path_out, 'affine', '{}_vol_{}_affine.mat'.format(basename, itervol)))
            affine = localtxp.parameters
            print('...From affine to regression parameters')
            T, R = my_ants_affine_to_distance(affine, 'rad')
            Tr.append(T)
            Rt.append(R)

            # Store for FD
            print('...Store FD')

            ptsw = ants.apply_transforms_to_points(3, pts, mytx['fwdtransforms'])
            PTW.append(ptsw)
            
            # // Apply transformation
            print('...Appply transformation')
            mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=mytx['fwdtransforms'], interpolator='bSpline')
            ants.image_write(mywarpedimage, os.path.join(path_out, 'warped', '{}_vol_{}_warped.nii.gz'.format(basename, itervol)))

            del(mywarpedimage)
            del(myvol)
            
            # Step needed to read the warped image
            print('...Read warp image')

            nii2 = nb.load(os.path.join(path_out, 'warped', '{}_vol_{}_warped.nii.gz'.format(basename, itervol)))
            mywarp = nii2.get_fdata()
            data_warped[..., itervol] = mywarp

        # # // Compute and save FD
        print('Compute and save FD')
        temp = np.asarray(PTW)
        temp = np.transpose(temp, (1, 2, 0))  # now shape (30, 10, 20)
        FDdiff = np.diff(temp, axis=-1)

        FD = np.abs(FDdiff)
        FD = np.mean(FD, axis=0)
        FD = np.sum(FD, axis=0)
        FD = np.hstack((0, FD))

        # // Save motion traces intra-run as .csv
        Tr = np.asarray(Tr)
        Rt = np.asarray(Rt)

        print('Save motion traces')
        data_dict = {
        'Tx': Tr[:, 0],
        'Ty': Tr[:, 1],
        'Tz': Tr[:, 2],
        'Rx': Rt[:, 0],
        'Ry': Rt[:, 1],
        'Rz': Rt[:, 2],
        'FD': FD}

        pd_ses = pd.DataFrame(data=data_dict)
        pd_ses.to_csv(os.path.join(path_out, 'motion_traces', '{}_motion.csv'.format(basename)), index=False)

        # # // Save warped images as 4D array
        print('...Save Warped images')
        img = nb.Nifti1Image(data_warped, header=nii.header, affine=nii.affine)
        nb.save(img, os.path.join(path_out, '{}_warped.nii.gz'.format(basename)))
        print('Exit.')

        return(Tr, Rt, FD)

    else:
        print('Across runs moco')

        print('This is a test')

        # initial = "/mnt/f/processed_MAU/fMRI/moco/sess-1/singleRun/run-3/initial.txt"
        moving = ants.image_read(path_moving4D)
        print('...Find trasformation matrix for {}'.format(basename))
        path_trx =  os.path.join(path_out, 'affine/')
        mytx = ants.registration(fixed=reference, moving=moving, type_of_transform ='Affine', mask=mask, outprefix=path_trx)
        # mytx = ants.registration(fixed=reference, moving=moving, restrict_transformation=(1,1,0,1,1,0), type_of_transform ='Affine', mask=mask, outprefix=path_trx)

        # mytx = ants.registration(fixed=reference, moving=moving, type_of_transform ='Affine',initial_transform=initial, mask=mask, outprefix=path_trx)
        # mytx = ants.registration(fixed=reference, moving=moving, type_of_transform ='Translation',
        #                          aff_shrink_factors=(1), 
        #                          aff_smoothing_sigmas=(0),
        #                          aff_iterations=(0),
        #                          flow_sigma=1, total_sigma=0,
        #                          aff_metric="MI",
        #                          initial_transform=initial, outprefix=path_trx, verbose=True)
        
        print('hello')
        
        # // Apply transformation
        mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=mytx['fwdtransforms'], interpolator='bSpline')
        ants.image_write(mywarpedimage, os.path.join(path_out, 'warped', '{}_warped_affine.nii.gz'.format(basename)))
    