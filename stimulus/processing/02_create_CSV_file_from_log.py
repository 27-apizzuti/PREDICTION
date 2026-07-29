"""
Created on Mon May 30 15:07:59 2022

Create BrainVoyager protocol file PRT in volumes using .log file

@author: apizz
"""

import pandas as pd
import numpy as np
import glob
import os


PATH_IN = '/mnt/h/PREDICTION'
SUBJ = ['sub-03']
SESS = ['01']

for itersu, su in enumerate(SUBJ):
    for se in SESS:
        PATH_OUT = os.path.join(PATH_IN, su, 'VASO_fmri', 'Protocols', 'ses-{}'.format(se), 'Logging', 'CSV')
        print(PATH_OUT)
        if not os.path.exists(PATH_OUT):
            os.mkdir(PATH_OUT)
            print('Create output folder: {}'.format(PATH_OUT))

        # Find log files
        FILE_NAMES = glob.glob(os.fspath(os.path.join(PATH_IN, su, 'VASO_fmri', 'Protocols', 'ses-{}'.format(se), 'Logging', '*.log')))
        N_RUNS = len(FILE_NAMES)
        
        for r in range(0, N_RUNS):

            # Extract run information
            basename = os.path.splitext(FILE_NAMES[r])
            corename = basename[0].split("\\")[-1]
            info_se = corename.split("_")[2]
            info_run = corename.split("_")[3]


            # --------------------------------------------------
            # 1) Read file
            # --------------------------------------------------
            df = pd.read_table(FILE_NAMES[r], skiprows=9, delimiter="\t", header=None)
            df.columns = ["time", "type", "event"]
            df["event"] = df["event"].astype(str)

            # --------------------------------------------------
            # 2) Extract REST events (remove duplicates)
            # --------------------------------------------------
            rest_df = df[df["event"].str.startswith("REST_START")].copy()

            # Extract internal onset (e.g., 33.226)
            rest_df["internal_onset"] = rest_df["event"].str.extract(r"REST_START\s+([\d\.]+)")[0].astype(float)

            # Sort by log time and drop duplicate internal onsets (keep first)
            rest_df = rest_df.sort_values("time").drop_duplicates(subset="internal_onset", keep="first")

            rest_df["condition"] = "REST"
            rest_df["subcondition"] = None

            # --------------------------------------------------
            # 3) Extract BLOCK events
            # --------------------------------------------------
            block_df = df[df["event"].str.startswith("BLOCK_START")].copy()

            # Extract condition labels (first and second after '|')
            block_df["condition"] = block_df["event"].str.extract(r"\|\s*([^|]+)\s*\|")[0].str.strip()
            block_df["subcondition"] = block_df["event"].str.extract(r"\|\s*([^|]+)$")[0].str.strip()

            # --------------------------------------------------
            # 4) Combine REST + BLOCK
            # --------------------------------------------------
            events_df = pd.concat([rest_df, block_df], ignore_index=True)

            events_df = events_df[["time", "condition", "subcondition"]]

            # Sort chronologically
            events_df = events_df.sort_values("time").reset_index(drop=True)

            # --------------------------------------------------
            # 5) Compute end time and duration
            # --------------------------------------------------
            events_df["end_time"] = events_df["time"].shift(-1)

            # Set end of last event to end of run
            run_end = df["time"].max()
            events_df.loc[events_df["end_time"].isna(), "end_time"] = run_end

            events_df["duration"] = events_df["end_time"] - events_df["time"]

            # --------------------------------------------------
            # 6) Final result
            # --------------------------------------------------
            print("================================")
            print("Subject {}, {}".format(su, info_run))
            
            # Reorder columns: condition, subcondition, time, end_time, duration
            events_df[["time", "end_time", "duration"]] = events_df[["time", "end_time", "duration"]].round(3).multiply(1000)
            events_df = events_df[["condition", "subcondition", "time", "end_time", "duration"]]
            print(events_df)    

            # --------------------------------------------------
            # 7) Save to CSV
            # --------------------------------------------------
            output_file = os.path.join(PATH_OUT, '{}_{}_{}_{}_events.csv'.format(su, se, info_se, info_run))
            events_df.to_csv(output_file, index=False)
            print(f"Events saved to {output_file}")

print("Success.")