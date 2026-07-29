"""
Created on Wednesday 18/02/2026

Create BrainVoyager protocol file PRT in volumes using .json file (template)

@author: apizz
"""
import json
import os
import numpy as np
import pandas as pd

# Path to your JSON file
SUB = 'sub-03'
SESS = '01'
RUNS = ['01', '02', '03', '04', '05', '06', '07wb']

for ru in RUNS:
    FILE_PATH_IN = "/mnt/h/PREDICTION/{}/VASO_fmri/Protocols/ses-{}/Logging/CSV/{}_{}_ses-{}_run-{}_events.csv".format(SUB, SESS, SUB, SESS, SESS, ru)
    FILE_PATH_OUT = "/mnt/h/PREDICTION/{}/VASO_fmri/Protocols/ses-{}/Logging/CSV/{}_{}_ses-{}_run-{}_events.prt".format(SUB, SESS, SUB, SESS, SESS, ru)

    print('Working on {}'.format(FILE_PATH_IN))
    # --------------------------------------------------
    # Prepare PRT file
    # # // Write protocol file
    prtName = FILE_PATH_OUT
    file = open(prtName, 'w')

    header = ['FileVersion: 2\n',
    'ResolutionOfTime: ms\n',
    'Experiment: ThreeIllusionsParadigm\n',
    'BackgroundColor: 0 0 0\n',
    'TextColor: 255 255 202\n',
    'TimeCourseColor: 255 255 255\n',
    'TimeCourseThick: 3\n',
    'ReferenceFuncColor: 192 192 192\n',
    'ReferenceFuncThick: 2\n'
    'NrOfConditions: 8\n'
    ]

    file.writelines(header)
    # --------------------------------------------------
    # Load CSV
    # --------------------------------------------------
    print('Load CSV')

    events_df = pd.read_csv(FILE_PATH_IN)

    # Combine condition + subcondition into trial_type
    events_df["trial_type"] = events_df.apply(
        lambda row: f"{row['condition']}_{row['subcondition']}" 
                    if pd.notna(row['subcondition']) and row['subcondition'] != 'None' 
                    else row['condition'],
        axis=1
    )

    # Make lowercase for consistency
    events_df["trial_type"] = events_df["trial_type"].str.lower()

    # Sort by time
    events_df = events_df.sort_values("time").reset_index(drop=True)

    # --------------------------------------------------
    # Separate fixation vs rest
    # --------------------------------------------------
    rest_idx = events_df["trial_type"] == "rest"

    # Copy to avoid SettingWithCopyWarning
    events_df = events_df.copy()

    # Mark first and last REST as fixation
    rest_times = events_df[rest_idx].index
    if len(rest_times) > 0:
        events_df.loc[rest_times[0], "trial_type"] = "fixation"
        events_df.loc[rest_times[-1], "trial_type"] = "fixation"

    # --------------------------------------------------
    # Define colors for each trial type
    # --------------------------------------------------
    trial_labels = events_df["trial_type"].unique()
    color_dict = {
        "fixation": "Color: 64 64 64",
        "rest": "Color: 211 211 211",
        "apparent_motion_illusion": "Color: 255 0 0",
        "apparent_motion_control": "Color: 255 192 203",
        "kanizsa_illusion": "Color: 0 255 0",
        "kanizsa_control": "Color: 128 128 0",
        "watercolor_illusion": "Color: 0 0 255",
        "watercolor_control": "Color: 0 255 255"
    }

    # --------------------------------------------------
    # Round times to integers for TXT
    # --------------------------------------------------
    events_df["time"] = events_df["time"].round().astype(int)
    events_df["end_time"] = events_df["end_time"].round().astype(int)

    # --------------------------------------------------
    # Write PRT file
    # --------------------------------------------------
    print('Write PRT file')

    for cond in trial_labels:
        cond_rows = events_df[events_df["trial_type"] == cond]
        n = len(cond_rows)

        if n == 0:
            continue

        # Write trial name and number of repetitions
        file.writelines(f"\n{cond}\n{n}\n")

        # Write start-end times
        for _, row in cond_rows.iterrows():
            file.writelines(f"{row['time']} {row['end_time']}\n")

        # Write color
        color = color_dict.get(cond, "Color: 128 128 128\n")  # default gray if missing
        file.writelines(f"{color}\n")



    # # Write
    # Labels = ['fixation', 'rest', 'apparent_motion_illusion', 'apparent_motion_control', 'kanizsa_illusion', 'kanizsa_control', 'watercolor_illusion', 'watercolor_control']
    # Colors = ['Color: 64 64 64', 'Color: 211 211 211', 'Color: 255 0 0', 'Color: 255 192 203', 'Color: 0 255 0', 'Color: 128 128 0', 'Color: 0 0 255', 'Color: 0 255 255']

    # for it, cond in enumerate(Labels):
        
    #     idx = np.asarray(conditions_list) == cond
    #     n = np.sum(idx) # Number of repetitions per condition

    #     temp_start = np.asarray(cond_start)[idx]    
    #     temp_end = np.asarray(cond_end)[idx]
        
    #     print(n)

    #     file.writelines(['\n{}\n{}\n'.format(cond, n)])

    #     for i in range(n):
    #         file.writelines(['{} {}\n'.format(temp_start[i], temp_end[i])])

    #     file.writelines(['{}\n'.format(Colors[it])])
    # file.close()
