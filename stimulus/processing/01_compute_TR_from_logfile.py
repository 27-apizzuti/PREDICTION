"""
Created on Mon May 30 15:07:59 2022

Evaluate nulled and Not Nulled TR from log. file.

@author: apizz
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import glob
import os


PATH_IN = "/mnt/h/PREDICTION"
SUBJ = ['sub-03']
SESS = '01'
my_dpi = 96

for itersu, su in enumerate(SUBJ):
    
    delta_list = []
    last_trigger = []

    FILE_NAMES = glob.glob(os.fspath(os.path.join(PATH_IN, su, 'VASO_fmri', 'Protocols', 'ses-{}'.format(SESS), 'Logging', '*.log')))
    PATH_OUT = os.path.join(PATH_IN, su, 'VASO_fmri', 'Protocols', 'ses-{}'.format(SESS))
        
    N_RUNS = len(FILE_NAMES)

    # Create simple TR file with TR information
    readme = os.path.join(PATH_OUT, 'README.txt')
    file = open(readme, 'w')
    file.writelines(['TR summary. Below the mean and the std of BOLD-VASO, VASO-BOLD, avgTot_TR\n'])
    
    for r in range(0, N_RUNS):
        
        # Extract run information
        basename = os.path.splitext(FILE_NAMES[r])
        corename = basename[0].split("\\")[-1]
        info_run = corename.split("_")[2]

        print(basename)
        print(info_run)


        # // Read log file
        df = pd.read_table(FILE_NAMES[r], skiprows=9, delimiter = "\t")   # put back to skiprows=18
        df_array = df.values

        idx = df_array[:, -1] == 'Keypress: 5'   # Horizontal
        key5 = df_array[idx, :]

        # Remove first BOLD, VASO couple
        # Count
        n = len(key5)
        if n % 2:
            n = n - 1 # se e dispari
            lab = ['B', 'V'] * int(n/2)
            lab.append('B')
        else:
            lab = ['B', 'V'] * int(n/2)

        labT = []
        deltaT = np.zeros(len(key5)-2)
        
        for it in range(1, len(key5)-1):
            deltaT[it-1] = float(key5[it+1, 0]) - float(key5[it, 0])
            labT.append("{}-{}".format(lab[it], lab[it+1]))
        
        delta_list.append(deltaT)
        last_trigger.append(key5[-1, 0])

        idx1 = np.asarray(labT) == 'B-V'
        idx2 = np.asarray(labT) == 'V-B'

        BV = deltaT[idx1]
        VB = deltaT[idx2]
        
        if len(BV) < len(VB):
            pairT= BV + VB[0:len(BV)]

            print(np.shape(BV))
            print(np.shape(VB))

        elif len(VB) < len(BV):
            pairT= VB + BV[0:len(BV)]
        else:
            pairT= VB + BV

        print(len(VB))
        print(len(BV))
            
       
        print("BOLD-VASO: mean={}+/-{}".format(np.mean(BV), np.std(BV)))
        print("VASO-BOLD: mean={}+/-{}".format(np.mean(VB), np.std(VB)))
        print("Averaged TR {}".format(np.mean(deltaT)))
        print("pairTR: mean={}+/-{}".format(np.mean(pairT), np.std(pairT)))


        # Fill in the .txt file
        file.writelines(['Run {}\n'.format(r+1)])
        file.writelines(['VASO-BOLD ({})+/-{}\n'.format(np.mean(VB), np.std(VB))])
        file.writelines(['BOLD-VASO ({})+/-{}\n'.format(np.mean(BV), np.std(BV))])
        file.writelines(['avgTR {}\n'.format(np.mean(deltaT))])
        file.writelines(['pairTR ({})+/-{}\n'.format(np.mean(pairT), np.std(pairT))])
    
    file.close()
# ----------------------------------------------------------
# Plotting here
N_RUNS = len(delta_list)
fig, axs = plt.subplots(nrows=N_RUNS, ncols=1, figsize=(1920/my_dpi, 1080/my_dpi), dpi=my_dpi)

for it in range(0, N_RUNS):
    x = np.arange(0, len(delta_list[it])-1)
    y = np.abs(np.diff(delta_list[it])) * 1000
    
    axs[it].bar(x, y, width=1)
     
    axs[it].set_xlabel('Time [Volumes]')
    axs[it].set_ylabel('Delta TRs [ms]')
    axs[it].axhline(y=600, color='green')
    axs[it].axhline(y=620, color='red')
    # axs[it].axhline(y=585, color='red')
    if it > 0:
        axs[it].set_ylim([580, 630])
    axs[it].margins(x=0)
 
    axs[it].set_title('RUN-{} (last trigger: {})'.format(r, last_trigger[it]))
plt.tight_layout()

plt.suptitle('Time of scanner triggers arrival {}, session {}'.format(su, SESS))
plt.tight_layout()
plt.savefig(os.path.join(PATH_IN, su, 'VASO_fmri', 'Protocols', 'ses-{}'.format(SESS), 'Scanner_triggers_times.jpg'), bbox_inches = 'tight', dpi=my_dpi)


