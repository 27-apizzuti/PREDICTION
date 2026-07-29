#!/usr/bin/env python
from psychopy import core, visual, event, gui, logging, monitors
import time
import datetime
import os
import numpy as np
import string
from psychopy.visual import DotStim
import random

# =============================================================================
# Default parameters
# =============================================================================
# For TR = 1s; 10 ON/FF ; Start with BASELINE; nTR = 400 (6.66min)  
outputPrefix = 'test_output_LOG'
triggerKey = '5'
exitKey = 'q'
numTrials = 3    # 20
visStimDur = 5   # 10 In TR
restDur = 5      # 10 In TR
# =============================================================================
# Prepare monitor and window
# =============================================================================
# Set monitor information
distanceMon = 99  # [99] in scanner
widthMon = 30  # [30] in scanner

PixW = 1920  # [1024.0] at Maastricht
PixH = 1200  # [768.0] at Maastricht

moni = monitors.Monitor('testMonitor', width=widthMon, distance=distanceMon)
moni.setSizePix([PixW, PixH])  # [1920.0, 1080.0] in psychoph lab

# =============================================================================
# Initiate GUI and LOG file
# =============================================================================
defaultScreenRes = [PixW, PixH]
myFields = {
    'Log Prefix': outputPrefix,
    'Trigger': triggerKey,
    'Numer of trials per position': numTrials,
    'rest dur [TR]': restDur,
    'activity dur [TR]': visStimDur
}
configDlg = gui.DlgFromDict(dictionary=myFields, title='Run Configuration')

if not configDlg.OK:
    print('User Cancelled')
    core.quit()

outputPrefix = myFields.get('Log Prefix')
triggerKey = myFields.get('Trigger')
numTrials = int(myFields.get('Numer of trials per position'))
restDur = int(myFields.get('rest dur [TR]'))
visStimDur = int(myFields.get('activity dur [TR]'))

# =============================================================================
# Prepare LOG file
# =============================================================================
exp_clock = core.Clock() # Create clock first
flicker_clock = core.Clock()

# --- THE FIX: Tell the logger to use this specific clock ---
logging.setDefaultClock(exp_clock)
LogFileName = os.path.join(os.getcwd(), "{}.log".format(outputPrefix))
logFile = logging.LogFile(LogFileName, logging.DATA, 'w')

# Log monitor info
logFile.write('MonitorDistance=' + str(distanceMon) + 'cm' + '\n')
logFile.write('MonitorWidth=' + str(widthMon) + 'cm' + '\n')
logFile.write('PixelWidth=' + str(PixW) + '\n')
logFile.write('PixelHeight=' + str(PixH) + '\n')

# =============================================================================
# Define stimulus with a rectangular fied of view + custom position
# =============================================================================

backColor = [-0.5, -0.5, -0.5]  # from -1 (black) to 1 (white)

# Set screen:
win = visual.Window(size=(PixW, PixH),
                    screen=0,
                    winType='pyglet',  # winType : None, ‘pyglet’, ‘pygame’
                    allowGUI=True,
                    allowStencil=True,
                    fullscr=True,  # for psychoph lab: fullscr = True
                    monitor=moni,
                    color=backColor,
                    colorSpace='rgb',
                    units='deg',
                    blendMode='avg'
                    )

# Fixation dot - center [black]
dotFix = visual.Circle(
    win,
    autoLog=False,
    name='dotFix',
    units='deg',
    radius=0.075,
    fillColor=[0.0, 0.0, 0.0],
    lineColor=[0.0, 0.0, 0.0],
    )

# Set initial text
triggerText = visual.TextStim(
    win=win,
    color='white',
    height=0.5,
    text='Experiment will start soon. Waiting for scanner'
    )

# 1. Define your Radial Stimuli
stimA = visual.RadialStim(win, tex="sqrXsqr", color=1, mask="none", units='deg',
                          pos=(0, 0), angularRes=200, size=[100, 100],
                          visibleWedge=[0, 360], radialCycles=35, angularCycles=12)

stimB = visual.RadialStim(win, tex="sqrXsqr", color=-1, mask="none", units='deg',
                          pos=(0, 0), angularRes=200, size=[100, 100],
                          visibleWedge=[0, 360], radialCycles=35, angularCycles=12)
flashRate = 0.125

# 1. Define the possible labels
#positions_keys = ['Left', 'Right', 'Up', 'Down']

positions_keys = ['Right']

# 2. How many times should EACH position repeat?
reps_per_pos = numTrials

# 3. Create the master list (this will have 12 items: 4 positions * 3 reps)
sequence = positions_keys * reps_per_pos

# 4. Pseudorandomize! 
# This shuffles the list in-place so the order is random every time you run it.
#random.seed(42) # Use system time as seed, or a fixed number (e.g., 42) for reproducibility
#random.shuffle(sequence)
numTrials = len(sequence)
print(f"Experimental Sequence: {sequence}")

# Define the 4 positions (x, y) in degrees
pos_coords = {
    'Right': (1.75, 0),
    'Left': (-1.75, 0),
    'Up': (0, 1.75),
    'Down': (0, -1.75)
}

# 2. Define the Rectangular Aperture
size_vert = (1.07, 2.1)
size_horiz = (2.1, 1.07)   # only needed for other quadrant; ignore it for us as we only want the right part

# Adjust 'size' to the dimensions of the rectangle you want.
rect_aperture = visual.Aperture(win, shape='square', units='deg')

# Ensure aperture is off initially
rect_aperture.enabled = False
# =============================================================================
# START HERE
# =============================================================================
# Initialize counters
total_trs_per_trial = restDur + visStimDur

logFile.write(f"Total_Trials: {numTrials}\n")
logFile.write(f"Planned_TRs_Total: {numTrials * total_trs_per_trial}\n")

target_TRs = numTrials * total_trs_per_trial
logFile.write(f"Coordinates patch: {pos_coords[positions_keys[0]]}\n")
logFile.write(f"Dimension patch: {size_vert}\n")


# --- Log Sequence Information ---
logFile.write(f"Experimental_Sequence: {','.join(sequence)}\n")
triggerText.draw()
win.flip()

# 1. Wait for the very first trigger to start the experiment
event.waitKeys(keyList=[triggerKey])

# Reset clock
exp_clock.reset()

# Log
logging.log(level=logging.DATA, msg=f"StartOfRun {outputPrefix}")
total_tr_counter = 1  # We just received the first one
logging.log(level=logging.DATA, msg=f"TR {total_tr_counter}")

for trial_idx, pos_name in enumerate(sequence):
    
    # 1. Update positions for this specific trial
    current_pos = pos_coords[pos_name]
    
    # 2. Determine Orientation: Flip size if Up or Down
    if pos_name in ['Up', 'Down']:
        rect_aperture.size = size_horiz
    else:
        rect_aperture.size = size_vert
    
    stimA.setPos(current_pos)
    stimB.setPos(current_pos)
    
    # Important: The aperture needs to move WITH the stimulus
    rect_aperture.setPos(current_pos) 
    
    # --- TRIAL LOOP (Counting TRs) ---
    if trial_idx == 0:
        trial_tr_count = 1
    else:
        trial_tr_count = 0
    while trial_tr_count < total_trs_per_trial:  

        rect_aperture.enabled = False
        dotFix.draw()
        
        # Determine if we are in REST or ACTIVITY
        if trial_tr_count < restDur:
            # REST PHASE
            rect_aperture.enabled = False
            
        else:
            # ACTIVITY PHASE
            rect_aperture.enabled = True            
            # Flicker logic based on time
            if (flicker_clock.getTime() // flashRate) % 2 == 0:
                stimA.draw()
            else:
                stimB.draw()
            
                
        win.flip()

        # 2. Check for the Trigger (keypress '5') to increment the TR count
        # --- TRIGGER DETECTION ---
        keys = event.getKeys(keyList=[triggerKey, exitKey])
        for key in keys:
            if key == triggerKey:
                # ADVANCE THE EXPERIMENT
                trial_tr_count += 1
                total_tr_counter += 1
                
                print(total_tr_counter)
                
                # Calculate phase-specific TR (TR2)
                if trial_tr_count <= restDur:
                    tr2 = trial_tr_count
                    phase = "REST"
                else:
                    tr2 = trial_tr_count - restDur
                    phase = "STIM"

                # LOGGING
                logging.log(level=logging.DATA, msg=f"TR {total_tr_counter}")
                
                # Only log phase start on the first TR of that phase
                if trial_tr_count == 1:
                    logging.log(level=logging.DATA, msg=f"REST_START {exp_clock.getTime():.3f} | Trial {trial_idx}")
                elif trial_tr_count == restDur + 1:
                    logging.log(level=logging.DATA, msg=f"STIM_START_{pos_name} {exp_clock.getTime():.3f} | Trial {trial_idx}")
                
            elif key == exitKey:
                win.close()
                core.quit()
    if (total_tr_counter == target_TRs):
        logging.log(level=logging.DATA, msg=f"End of the experiment")
        
# Finish up
win.close()
core.quit()