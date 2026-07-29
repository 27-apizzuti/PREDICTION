"""
Created on Wednesday 18/02/2026

Create BrainVoyager protocol file PRT in volumes using .json file (template)

@author: apizz
"""
import json
import os
import numpy as np

# Path to your JSON file
pattern_type = 3
FILE_PATH_IN = "/mnt/h/PREDICTION/stimulation/designs/3paradigms_stimulation_pattern_{}.json".format(pattern_type)
PATH_OUT = "/mnt/h/PREDICTION/stimulation/designs/"

# Duration defined by the user in the stimulus script (psychopy)
STIM_DUR = 6 # TR
FIX_DUR = 3 # TR, at the beginning and at the end
REST_DUR = [8, 9, 7] # TR, according to jitter [0, 1, 2]
# -------------------------
# Open the json file
with open(FILE_PATH_IN, "r", encoding="utf-8") as f:
    data = json.load(f)

print(data)           # Entire content
print(type(data))     # Usually dict or list

nr_stim_conditions = len(data)   # Number of stimulus conditions (consider 3 illusions + 3 controls)
conditions_list = []
cond_start = []
cond_end = []
counter_blocks = 0

conditions_list.append('fixation') 
cond_start.append(1)
cond_end.append(1+FIX_DUR-1)
print(conditions_list[0])

for it in range(0, nr_stim_conditions):
    name_cond = '{}_{}'.format(data[it]['paradigm'], data[it]['condition']) # Extracting the condition name
    conditions_list.append(name_cond)
    
   
    start = cond_end[counter_blocks] + 1       # Use the end point of the previous block + 1 (assuring not-overlapping blocks)
    cond_start.append(start)
    counter_blocks += 1

    end = cond_start[counter_blocks] + STIM_DUR-1   # Use the start point of the current block + DURATION (assuring not-overlapping blocks)
    cond_end.append(end)
    
    print('Adding condition: {}'.format(name_cond))
    print('Counter: {}'.format(counter_blocks))
    print(' start: {}'.format(start))
    print(' end: {}'.format(end))

    
    jitter = '{}'.format(data[it]['jitter'])
    conditions_list.append('rest')
    
    start = cond_end[counter_blocks] + 1       # Use the end point of the previous block + 1 (assuring not-overlapping blocks)
    cond_start.append(start)
    counter_blocks += 1
    

    end = cond_start[counter_blocks] + REST_DUR[int(jitter)] -1   # Use the start point of the current block + DURATION (assuring not-overlapping blocks)
    cond_end.append(end)

    print('Adding condition: rest')
    print('Counter: {}'.format(counter_blocks))
    print(' start: {}'.format(start))
    print(' end: {}'.format(end))
    

# Appending the last fixation
conditions_list.append('fixation')
start = cond_end[counter_blocks] + 1       # Use the end point of the previous block + 1 (assuring not-overlapping blocks)
cond_start.append(start)
counter_blocks += 1
end = cond_start[counter_blocks] + FIX_DUR-1   # Use the start point of the current block + DURATION (assuring not-overlapping blocks)
cond_end.append(end)

print(conditions_list)
print(cond_start)
print(cond_end)


# // Write protocol file
prtName = os.path.join(PATH_OUT, 'Protocol_pattern_{}.prt'.format(pattern_type))
file = open(prtName, 'w')
header = ['FileVersion: 2\n',
'ResolutionOfTime: volumes\n',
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

# Write
Labels = ['fixation', 'rest', 'apparent_motion_illusion', 'apparent_motion_control', 'kanizsa_illusion', 'kanizsa_control', 'watercolor_illusion', 'watercolor_control']
Colors = ['Color: 64 64 64', 'Color: 211 211 211', 'Color: 255 0 0', 'Color: 255 192 203', 'Color: 0 255 0', 'Color: 128 128 0', 'Color: 0 0 255', 'Color: 0 255 255']

for it, cond in enumerate(Labels):
    
    idx = np.asarray(conditions_list) == cond
    n = np.sum(idx) # Number of repetitions per condition

    temp_start = np.asarray(cond_start)[idx]    
    temp_end = np.asarray(cond_end)[idx]
    
    print(n)

    file.writelines(['\n{}\n{}\n'.format(cond, n)])

    for i in range(n):
        file.writelines(['{} {}\n'.format(temp_start[i], temp_end[i])])

    file.writelines(['{}\n'.format(Colors[it])])
file.close()
