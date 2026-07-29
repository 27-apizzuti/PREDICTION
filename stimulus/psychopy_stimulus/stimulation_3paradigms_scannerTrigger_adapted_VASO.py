"""
Stimulation script that shows stimuli for 3 poradigms (control + feedback conditions)
# This stimulus adapted to:
- make all stimuli flickering at the same frequency 
- The position of AM and Kanizsa is based on the middle line of the segment inside-outside radius watercol illusion (1.75)
- AM intrinsic frequency is set to smoothly appear with respect to our TR (slightly adapted from Schneider 2019)
- Trigger TR counting for baseline and stim duration is based on totalTR x2
- Rest Jitter logic 0 = 8TR; 1 = 9TR; 2 = 7TR
- AM and kanisza black area is matched
- Kanizsa positioning is inspired by Kok rational (not exactly the same)
- The stimulated area is a rectangle with dimensions:
    - width = size apparent motion (1.07)
    - height = (1.75 (pos) - kanizsa radius ) * 2 = (2.1)
    - Area = 2.247
Alessandra Pizzuti
30/01/2026
01/03/2026
"""
from psychopy import core , logging, event, visual, gui, monitors
from psychopy.hardware import keyboard
import numpy as np
import os
import random
import json

# ==================================================================================================
# User input parameters
# ==================================================================================================
PATH_IN_DESIGN = "C:\\Users\\apizz\\Desktop\\stim\\designs"

# FLASHING RATE (WC and K illusion + WC and K control)
STIM_FLICKER_ON = 1  # in seconds
STIM_FLICKER_OFF = 1  # in seconds
STIM_FLICKER_CYCLE = STIM_FLICKER_ON + STIM_FLICKER_OFF  # in seconds

# APPARENT MOTION
# From Pizzuti/Schneider/Muckli: stimulus presentation ~ 160 ms and iti of ~60 ms
AM_FRAME_DUR = 0.180  # 160 ms
AM_ISI_DUR   = 0.070  # 60 ms
AM_CYCLE = 2 * (AM_FRAME_DUR + AM_ISI_DUR)  # 0.44 s
SQUARE_SIZE = 1.07
INDUCER_COLOR = 'black'
IF_STIM_FLICKER_ON = 'True' # impose the flashing rate to AM as well; if 'False' the AM is continuosly on the screen for the entire block duration

# KANIZSA
PACMAN_RADIUS = 0.7

# WATERCOLOR ILLUSION
WATERCOLOR_RADIUS = 1
OUTER_RADIUS_OFFSET = 1.5
WATERCOLOR_FREQUENCY = WATERCOLOR_RADIUS * 12
WATERCOLOR_LINEWIDTH = 4
WATERCOLOR_OFFSET = 0.06
watercolor_midline_radius = WATERCOLOR_RADIUS + (OUTER_RADIUS_OFFSET/2) # This is the coordinates of AM and Kanizsa

# STIMULUS TIMING // Slab VASO acquisition 
TR = 3.688
BASELINE_INITIAL = 3  # in TR (paired TR, meaning that 6 TR need to be sent)
BASELINE_FINAL = 3  # In TR (paired TR)
DURATION_STIMULATION = 6 # in TR (paired TR)
DURATION_REST = 8 # In TR (paired TR) # There is a jitter [0, 1, 2] making the DURATION [8, 9, 7]

# PREPARE MONITOR & BACKGROUND COLOR
DISTANCE_MONITOR = 99  # [58] in psychoph lab [99] in scanner
WIDTH_MONITOR = 30  # [53] in psychoph lab [30] in scanner
PIX_WIDTH = 1920.0  # [1920.0] in psychopy lab [1920.0] in scanner
PIX_HEIGHT = 1200.0  # [1080.0] in psychoph lab [1200.0] in psychoph lab
BACKGROUND_COLOR = [0.4, 0.4, 0.4]  # from -1 (black) to 1 (white)

# =============================================================================
#               Initial experiment settings
# =============================================================================
# Load a keyboard to enable abortion.
defaultKeyboard = keyboard.Keyboard()

# Set initial values
expName = '3paradigms'
expInfo = {'participant': 'sub-0x',
           'session': 'ses-0x',
           'run': 'run-0x',
           'pattern': [1, 2, 3],
           }

# Load a GUI in which the preset parameters can be changed.
dlg = gui.DlgFromDict(dictionary=expInfo,
                      sortKeys=False,
                      title=expName
                      )

if dlg.OK == False:
    core.quit()  # Abort if user pressed cancel

# Name and create specific subject folder
sub_folder_name = f"{expInfo['participant']}"
if not os.path.isdir(sub_folder_name):
    os.makedirs(sub_folder_name)

# Name and create specific session folder
ses_folder_name = f"{expInfo['participant']}/{expInfo['session']}"
if not os.path.isdir(ses_folder_name):
    os.makedirs(ses_folder_name)

# =============================================================================
# Prepare logfile
# =============================================================================
# Define a name so the log-file so it can be attributed to subject/session/run
logfile_name = (
    ses_folder_name
    + os.path.sep
    + f"{expInfo['participant']}"
    + f"_{expInfo['session']}"
    + f"_{expInfo['run']}"
    + f"_pattern-{expInfo['pattern']}"
    + '_3paradigms'
    )

# Save a log file and set level for msg to be received
logfile = logging.LogFile(f'{logfile_name}.log', level=logging.INFO)

# Set console to receive warnings
logging.console.setLevel(logging.WARNING)

# =============================================================================
# Prepare monitor and window
# =============================================================================
moni = monitors.Monitor('testMonitor', width=WIDTH_MONITOR, distance=DISTANCE_MONITOR)
moni.setSizePix([PIX_WIDTH, PIX_HEIGHT])

# log monitor info
logfile.write('MonitorDistance=' + str(DISTANCE_MONITOR) + 'cm' + '\n')
logfile.write('MonitorWidth=' + str(WIDTH_MONITOR) + 'cm' + '\n')
logfile.write('PixelWidth=' + str(PIX_WIDTH) + '\n')
logfile.write('PixelHeight=' + str(PIX_HEIGHT) + '\n')

# set screen:
window = visual.Window(size=(PIX_WIDTH, PIX_HEIGHT),
                      screen = 0,
                      winType='pyglet',  # winType : None, ‘pyglet’, ‘pygame’
                      # allowGUI=False,
                      allowGUI=True,
                      allowStencil=False,
                      fullscr=True,  # for psychoph lab: fullscr = True
                      monitor=moni,
                      color=BACKGROUND_COLOR,
                      colorSpace='rgb',
                      units='deg',
                      blendMode='avg',
                      )

# =============================================================================
# Initialize text messages
# =============================================================================
# Set initial text
trigger_text = visual.TextStim(
    win=window,
    color='white',
    height=1,
    text='Experiment will start soon. Waiting for scanner'
    )

dot = visual.Circle(window, radius=0.05, fillColor='green', pos=(0, 0), autoLog=False)

# =============================================================================
# Load block order
# =============================================================================
with open(os.path.join(PATH_IN_DESIGN, "3paradigms_stimulation_pattern_{}.json".format(expInfo['pattern'])), "r") as f:
    blocks = json.load(f)

nr_blocks = len(blocks)
duration_experiment_total = (
        BASELINE_INITIAL
        + BASELINE_FINAL
        + (DURATION_STIMULATION * nr_blocks)
        + (DURATION_REST * nr_blocks)
)
print('Total number of TR: {}'.format(duration_experiment_total))

print(blocks)
# ==================================================================================================
#                       Functions for experimental procedure
# ==================================================================================================
# // Get scanner triggers & buttom box responses
def poll_keyboard():
    global nTR, nTR1, nTR2
    global attention_key_times
    global exit_requested

    attention_key_times = []

    keys = event.getKeys(timeStamped=experiment_clock)

    for key, t in keys:

        # --- scanner trigger ---
        if key == '5':
            nTR += 1
            if nTR % 2 == 1:
                nTR1 += 1
            else:
                nTR2 += 1

            logging.data(
                f"TR {nTR} | TR1 {nTR1} | TR2 {nTR2}"
            )

        # --- attention task ---
        elif key == '1':
            attention_key_times.append(t)

        # --- emergency exit ---
        elif key == 'escape':
            exit_requested = True
# --------------------------------
# QUIT
def check_for_exit():
    if exit_requested:
        core.quit()
# ---------------------------------
def run_attention_task(current_time):
    global last_target_time, next_target_time, target_active
    global n_targets_presented, n_targets_detected, current_target_pressed

    # --- start new target ---
    if (not target_active
            and (current_time - last_target_time) >= next_target_time
            and block_counter < nr_blocks):

        dot.color = 'red'
        target_active = True
        last_target_time = current_time
        current_target_pressed = False
        n_targets_presented += 1

        # log onset
        logging.data(f"ATTENTION_TARGET_ONSET {current_time:.3f}")

        # sample next interval
        next_target_time = np.random.uniform(
            mean_interval - jitter,
            mean_interval + jitter
        )

    # --- check for target offset ---
    if target_active and current_time >= (last_target_time + target_duration):
        dot.color = 'green'
        target_active = False
# ---------------------------------
def check_attention_response(current_time):
    global current_target_pressed, n_targets_detected, n_targets_missed

    for t in attention_key_times:
        if not current_target_pressed and last_target_time is not None:
            if (t - last_target_time) <= response_window:
                current_target_pressed = True
                n_targets_detected += 1
                logging.data(f"ATTENTION_TARGET_RESPONSE {t:.3f}")

    if last_target_time != 0.0:
        if (current_time - last_target_time) > response_window and not current_target_pressed:
            n_targets_missed += 1
            logging.data(
                f"ATTENTION_TARGET_MISSED {last_target_time + response_window:.3f}"
            )
            current_target_pressed = True
# ---------------------------------
# # Function that induces flickering between two illusion frames for:  WC, KANIZSA AND APPARENT MOTION ILLUSION
def draw_illusion_frame(paradigm, t):
    
    if paradigm == "apparent_motion":
        if IF_STIM_FLICKER_ON == 'True':
            phase = t % STIM_FLICKER_CYCLE
            if phase < STIM_FLICKER_ON:
                phase = t % AM_CYCLE
                if phase < AM_FRAME_DUR:
                    # Frame 1
                    stimuli["apparent_motion"]["illusion"]["frame1"]()

                elif phase < AM_FRAME_DUR + AM_ISI_DUR:
                    # ISI after frame 1 → draw nothing
                    pass

                elif phase < (2 * AM_FRAME_DUR + AM_ISI_DUR):
                    # Frame 2
                    stimuli["apparent_motion"]["illusion"]["frame2"]()
                else:
                    # ISI after frame 2 → draw nothing
                    pass
            else:
                pass
        else:
            phase = t % AM_CYCLE
            if phase < AM_FRAME_DUR:
                # Frame 1
                stimuli["apparent_motion"]["illusion"]["frame1"]()

            elif phase < AM_FRAME_DUR + AM_ISI_DUR:
                # ISI after frame 1 → draw nothing
                pass

            elif phase < (2 * AM_FRAME_DUR + AM_ISI_DUR):
                # Frame 2
                stimuli["apparent_motion"]["illusion"]["frame2"]()
            else:
                # ISI after frame 2 → draw nothing
                pass
            
    # stimulus display alternated between whole circles (500 ms) and one of the 20 inducer configurations (500 ms).
    elif paradigm == "kanizsa":
        phase = t % STIM_FLICKER_CYCLE

        if phase < STIM_FLICKER_ON:
            stimuli[paradigm]["illusion"]["illusory"]()
        else:
            # stimuli[paradigm]["illusion"]["non_illusory"]()
            pass

    else:  # watercolor
        phase = t % STIM_FLICKER_CYCLE
        if phase < STIM_FLICKER_ON:
            stimuli[paradigm]["illusion"]["illusory"]()
        else:
            # stimuli[paradigm]["illusion"]["non_illusory"]()
            pass
    dot.draw()

# Draw control condition frame
def draw_control_frame(paradigm, t):

    if paradigm == "kanizsa":
        phase = t % STIM_FLICKER_CYCLE

        if phase < STIM_FLICKER_ON:
            stimuli[paradigm]["control"]["static"]()
        else:
            # stimuli[paradigm]["illusion"]["non_illusory"]()
            pass

    elif paradigm == "apparent_motion":
        phase = t % STIM_FLICKER_CYCLE

        if phase < STIM_FLICKER_ON:
            stimuli["apparent_motion"]["illusion"]["frame1"]()
            stimuli["apparent_motion"]["illusion"]["frame2"]()
        else:
            pass

    else:  # watercolor
        phase = t % STIM_FLICKER_CYCLE

        if phase < STIM_FLICKER_ON:
            stimuli[paradigm]["control"]["static"]()
        else:
            # draw_wce_control_alt()
            pass
    dot.draw()
# ------------------------------------------
# Function to run a block of STIMULATION
def run_block(block):
    global nTR, nTR1, nTR2
    global block_counter

#    TR_start = nTR1
    TR_start = nTR
    block_clock = core.Clock()
    paradigm = block["paradigm"]
    condition = block["condition"]

    # at the start of each block
    logging.data(f"BLOCK_START {experiment_clock.getTime():.3f} | {block['paradigm']} | {block['condition']}")

    while nTR < np.sum(TR_start + DURATION_STIMULATION * 2):               #Since it is VASO it is multiplied by 2
        t = experiment_clock.getTime()
        poll_keyboard()

        if condition == "illusion":
            draw_illusion_frame(paradigm, block_clock.getTime())
        else:
            draw_control_frame(paradigm, t)

        dot.draw()
        window.flip()
        run_attention_task(t)
        check_attention_response(t)
        check_for_exit()

    block_counter += 1

# ------------------------------------------
# Function to run a block of REST
def run_rest(duration, block_params=None):
    global nTR, nTR1, nTR2
    rest_clock = core.Clock()
#    TR_start = nTR1
    TR_start = nTR
    
    if block_params != None:
        jitter = block_params["jitter"]
        if jitter == 1:
            duration = duration + 1
        elif jitter == 2:
            duration = duration - 1
        else:
            duration = duration
        logging.data(f"REST_START {experiment_clock.getTime():.3f} | duration with jitter {jitter} is {duration} in TR")

    # at the start of rest
    logging.data(f"REST_START {experiment_clock.getTime():.3f} | duration {duration:} in TR")

    while nTR < np.sum(TR_start + duration * 2): #while rest_clock.getTime() < duration:
        t = experiment_clock.getTime()
        poll_keyboard()
        dot.draw()
        window.flip()
        run_attention_task(t)
        check_attention_response(t)
        check_for_exit()

# ==================================================================================================
# Functions for kanizsa stimulus generation
# ==================================================================================================
# create a pacman shape
def make_pacman(window, radius=PACMAN_RADIUS, wedge_angle=90, n_vertices=60,
                pos=(0, 0), ori=0, color='black'):

    # angles for the full circle
    theta = np.linspace(
        np.deg2rad(wedge_angle / 2),
        2 * np.pi - np.deg2rad(wedge_angle / 2),
        n_vertices
    )

    # circle points
    vertices = [(0, 0)]  # center
    for t in theta:
        x = radius * np.cos(t)
        y = radius * np.sin(t)
        vertices.append((x, y))

    pacman = visual.ShapeStim(
        window,
        vertices=vertices,
        fillColor=color,
        lineColor=color,
        pos=pos,
        ori=ori,
        closeShape=True,
        autoLog=False
    )

    return pacman

# ----------------------------------------------------------
# create inducer line 
def make_line(
    window,
    center=(0, 0),
    length=PACMAN_RADIUS,
    angle=0,        # degrees
    line_width=4,
    color='black'
):
    half = length / 2
    theta = np.deg2rad(angle)

    dx = half * np.cos(theta)
    dy = half * np.sin(theta)

    start = (center[0] - dx, center[1] - dy)
    end   = (center[0] + dx, center[1] + dy)

    return visual.Line(
        window,
        start=start,
        end=end,
        lineWidth=line_width,
        lineColor=color,
        autoLog=False
    )

# ----------------------------------------------------------
# Arrange four pacmen into a Kanizsa square / ILLUSION
square_center = (0, 0) #  (1.5, -2.5)
inducer_spacing = 3  # degrees with respect to square center
def make_kanizsa_square(window, center=square_center, spacing=inducer_spacing,
                        radius=PACMAN_RADIUS, color='black'):

    cx, cy = center

    pacmen_and_lines = []

    # ===========
    # Add pacmen
    # ===========

    # top-left
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx - spacing, cy + spacing),
            ori=45,  # faces bottom-right
            color=color
        )
    )

    # top-right
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx + spacing, cy + spacing),
            ori=135,  # faces bottom-left
            color=color
        )
    )

    # bottom-left
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx - spacing, cy - spacing),
            ori=315,   # faces top-right
            color=color
        )
    )

    # bottom-right
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx + spacing, cy - spacing),
            ori=225,  # faces top-left
            color=color
        )
    )
    return pacmen_and_lines

# ----------------------------------------------------------
# Arrange four outward facing pacmen / CONTROL
def make_outward_facing_pacmen(window, center=square_center, spacing=inducer_spacing,
                        radius=PACMAN_RADIUS, color='black'):

    cx, cy = center

    pacmen_and_lines = []

    # ===========
    # Add pacmen
    # ===========

    # top-left
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx - spacing, cy + spacing),
            ori=225,  # faces bottom-right
            color=color
        )
    )

    # top-right
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx + spacing, cy + spacing),
            ori=315,  # faces bottom-left
            color=color
        )
    )

    # bottom-left
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx - spacing, cy - spacing),
            ori=135,   # faces top-right
            color=color
        )
    )

    # bottom-right
    pacmen_and_lines.append(
        make_pacman(
            window,
            radius=radius,
            pos=(cx + spacing, cy - spacing),
            ori=45,  # faces top-left
            color=color
        )
    )
    return pacmen_and_lines

# # ==========================================================================
# Create full-circle inducers (alternating stimulus)
def make_circle(window, radius=PACMAN_RADIUS, pos=(0, 0), color='black'):
    return visual.Circle(
        window,
        radius=radius,
        fillColor=color,
        lineColor=color,
        pos=pos,
        autoLog=False
    )

# ==========================================================================
# Arrange full-circle inducers in square (alternating stimulus)
def make_circle_square(window, center=square_center, spacing=inducer_spacing,
                       radius=PACMAN_RADIUS, color='black'):

    cx, cy = center

    circles_and_lines = []

    circles_and_lines.append(make_circle(window, radius, pos=(cx - spacing, cy + spacing), color=color))
    circles_and_lines.append(make_circle(window, radius, pos=(cx + spacing, cy + spacing), color=color))
    circles_and_lines.append(make_circle(window, radius, pos=(cx - spacing, cy - spacing), color=color))
    circles_and_lines.append(make_circle(window, radius, pos=(cx + spacing, cy - spacing), color=color))

    # ===========
    # Add lines
    # ===========

    # left
    circles_and_lines.append(
        make_line(
            window,
            center=(cx - (PACMAN_RADIUS / 2) - spacing, cy),
            length=PACMAN_RADIUS,
            angle=0,  # degrees
            line_width=5,
            color='black'
        )
    )

    # right
    circles_and_lines.append(
        make_line(
            window,
            center=(cx + (PACMAN_RADIUS / 2) + spacing, cy),
            length=PACMAN_RADIUS,
            angle=0,  # degrees
            line_width=5,
            color='black'
        )
    )

    # top
    circles_and_lines.append(
        make_line(
            window,
            center=(cx, cy + (PACMAN_RADIUS / 2) + spacing),
            length=PACMAN_RADIUS,
            angle=90,  # degrees
            line_width=5,
            color='black'
        )
    )

    # bottom
    circles_and_lines.append(
        make_line(
            window,
            center=(cx, cy - (PACMAN_RADIUS / 2) - spacing),
            length=PACMAN_RADIUS,
            angle=90,  # degrees
            line_width=5,
            color='black'
        )
    )

    return circles_and_lines
# ==================================================================================================
# Functions for watercolor illusion stimulus generation
# ==================================================================================================

def make_wce_contour(
    radius,
    amp,
    freq,
    pos=(0, 0),
    points_per_cycle=32
):
    """
    Generate a smooth sinusoidally modulated circular contour.
    Resolution scales with spatial frequency.
    """
    n_points = int(points_per_cycle * freq)

    th = np.linspace(0, 2*np.pi, n_points, endpoint=False)
    r = radius + amp * np.sin(freq * th)

    x = r * np.cos(th) + pos[0]
    y = r * np.sin(th) + pos[1]

    return np.column_stack([x, y])


def make_wce_illusion(
    window,
    pos=(0, 0),

    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=1.0,

    base_freq=48,        # MUST be integer
    amp=0.15,

    yellow=(1.0, 1.0, 0.2),
    blue=(0.1, 0.1, 1.0),
    line_width=8
):
    stimuli = []

    # ======================
    # INNER RING PAIR
    # ======================
    R1_inner = inner_radius
    R1_outer = inner_radius + ring_offset
    freq1 = int(base_freq)

    # inner contour (BLUE)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R1_inner,
                amp=amp,
                freq=freq1,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=blue,
            fillColor=None,
            autoLog=False
        )
    )

    # outer contour (YELLOW)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R1_outer,
                amp=amp,
                freq=freq1,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=yellow,
            fillColor=None,
            autoLog=False
        )
    )

    # ======================
    # OUTER RING PAIR
    # ======================
    R2_inner = R1_inner + OUTER_RADIUS_OFFSET
    R2_outer = R2_inner + ring_offset

    # scale frequency by radius ratio → snap to integer
    freq2 = max(1, int(round(base_freq * (R2_inner / R1_inner))))

    # inner contour (YELLOW)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R2_inner,
                amp=amp,
                freq=freq2,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=yellow,
            fillColor=None,
            autoLog=False
        )
    )

    # outer contour (BLUE)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R2_outer,
                amp=amp,
                freq=freq2,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=blue,
            fillColor=None,
            autoLog=False
        )
    )

    return stimuli


def make_wce_illusion_alt(
    window,
    pos=(0, 0),

    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=1.0,

    base_freq=12,        # MUST be integer
    amp=0.15,

    yellow=(1.0, 1.0, 0.2),
    blue=(0.1, 0.1, 1.0),
    line_width=8
):
    stimuli = []

    # ======================
    # INNER RING PAIR
    # ======================
    R1_inner = inner_radius
    R1_outer = inner_radius + ring_offset
    freq1 = int(base_freq)

    # inner contour (BLUE)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R1_inner,
                amp=amp,
                freq=freq1,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=yellow,
            fillColor=None,
            autoLog=False
        )
    )

    # outer contour (YELLOW)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R1_outer,
                amp=amp,
                freq=freq1,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=blue,
            fillColor=None,
            autoLog=False
        )
    )

    # ======================
    # OUTER RING PAIR
    # ======================
    R2_inner = R1_inner + OUTER_RADIUS_OFFSET
    R2_outer = R2_inner + ring_offset

    # scale frequency by radius ratio → snap to integer
    freq2 = max(1, int(round(base_freq * (R2_inner / R1_inner))))

    # inner contour (YELLOW)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R2_inner,
                amp=amp,
                freq=freq2,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=blue,
            fillColor=None,
            autoLog=False
        )
    )

    # outer contour (BLUE)
    stimuli.append(
        visual.ShapeStim(
            window,
            vertices=make_wce_contour(
                radius=R2_outer,
                amp=amp,
                freq=freq2,
                pos=pos
            ),
            closeShape=True,
            lineWidth=line_width,
            lineColor=yellow,
            fillColor=None,
            autoLog=False
        )
    )

    return stimuli

def split_indices_wrapped(n_points, n_segments, overlap=2):
    """
    Split indices into contiguous wrapped segments with slight overlap
    to ensure visual continuity.
    """
    seg_len = n_points // n_segments
    segments = []

    for i in range(n_segments):
        start = i * seg_len
        end = start + seg_len + overlap
        idx = np.arange(start, end) % n_points
        segments.append(idx)

    return segments


def make_wce_control(
    window,
    pos=(0, 0),

    inner_radius=1.0,
    ring_offset=0.06,
    OUTER_RADIUS_OFFSET=1.4,

    base_freq=12,
    amp=0.15,

    yellow=(1.0, 1.0, 0.2),
    blue=(0.1, 0.1, 1.0),
    line_width=8
):
    stims = []

    # -------- INNER PAIR --------
    R1_inner = inner_radius
    R1_outer = inner_radius + ring_offset
    freq1 = int(base_freq)

    inner1 = make_wce_contour(R1_inner, amp, freq1, pos)
    outer1 = make_wce_contour(R1_outer, amp, freq1, pos)

    segs1 = split_indices_wrapped(len(inner1), 2 * freq1)

    for i, seg in enumerate(segs1):
        col_a = yellow if i % 2 == 0 else blue
        col_b = blue if i % 2 == 0 else yellow

        stims.append(
            visual.ShapeStim(
                window,
                vertices=inner1[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_a,
                autoLog=False
            )
        )

        stims.append(
            visual.ShapeStim(
                window,
                vertices=outer1[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_b,
                autoLog=False
            )
        )

    # -------- OUTER PAIR --------
    R2_inner = R1_inner + OUTER_RADIUS_OFFSET
    R2_outer = R2_inner + ring_offset
    freq2 = max(1, int(round(base_freq * (R2_inner / R1_inner))))

    inner2 = make_wce_contour(R2_inner, amp, freq2, pos)
    outer2 = make_wce_contour(R2_outer, amp, freq2, pos)

    segs2 = split_indices_wrapped(len(inner2), 2 * freq2)

    for i, seg in enumerate(segs2):
        col_a = yellow if i % 2 == 0 else blue
        col_b = blue if i % 2 == 0 else yellow

        stims.append(
            visual.ShapeStim(
                window,
                vertices=inner2[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_a,
                autoLog=False
            )
        )

        stims.append(
            visual.ShapeStim(
                window,
                vertices=outer2[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_b,
                autoLog=False
            )
        )

    return stims

def make_wce_control_alt(
    window,
    pos=(0, 0),

    inner_radius=1.0,
    ring_offset=0.06,
    OUTER_RADIUS_OFFSET=1.4,

    base_freq=12,
    amp=0.15,

    yellow=(1.0, 1.0, 0.2),
    blue=(0.1, 0.1, 1.0),
    line_width=8
):
    stims = []

    # -------- INNER PAIR --------
    R1_inner = inner_radius
    R1_outer = inner_radius + ring_offset
    freq1 = int(base_freq)

    inner1 = make_wce_contour(R1_inner, amp, freq1, pos)
    outer1 = make_wce_contour(R1_outer, amp, freq1, pos)

    segs1 = split_indices_wrapped(len(inner1), 2 * freq1)

    for i, seg in enumerate(segs1):
        col_a = yellow if i % 2 == 0 else blue
        col_b = blue if i % 2 == 0 else yellow

        stims.append(
            visual.ShapeStim(
                window,
                vertices=inner1[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_b,
                autoLog=False
            )
        )

        stims.append(
            visual.ShapeStim(
                window,
                vertices=outer1[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_a,
                autoLog=False
            )
        )

    # -------- OUTER PAIR --------
    R2_inner = R1_inner + OUTER_RADIUS_OFFSET
    R2_outer = R2_inner + ring_offset
    freq2 = max(1, int(round(base_freq * (R2_inner / R1_inner))))

    inner2 = make_wce_contour(R2_inner, amp, freq2, pos)
    outer2 = make_wce_contour(R2_outer, amp, freq2, pos)

    segs2 = split_indices_wrapped(len(inner2), 2 * freq2)

    for i, seg in enumerate(segs2):
        col_a = yellow if i % 2 == 0 else blue
        col_b = blue if i % 2 == 0 else yellow

        stims.append(
            visual.ShapeStim(
                window,
                vertices=inner2[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_b,
                autoLog=False
            )
        )

        stims.append(
            visual.ShapeStim(
                window,
                vertices=outer2[seg],
                closeShape=False,
                lineWidth=line_width,
                lineColor=col_a,
                autoLog=False
            )
        )

    return stims

wce_illusion = make_wce_illusion(
    window,
    pos=square_center,
    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=OUTER_RADIUS_OFFSET,
    base_freq=WATERCOLOR_FREQUENCY,
    amp=0.15,
    line_width=WATERCOLOR_LINEWIDTH
)


wce_illusion_alt = make_wce_illusion_alt(
    window,
    pos=square_center,
    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=OUTER_RADIUS_OFFSET,
    base_freq=WATERCOLOR_FREQUENCY,
    amp=0.15,
    line_width=WATERCOLOR_LINEWIDTH
)

wce_control = make_wce_control(
    window,
    pos=square_center,
    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=OUTER_RADIUS_OFFSET,
    base_freq=WATERCOLOR_FREQUENCY,
    amp=0.15,
    line_width=WATERCOLOR_LINEWIDTH
)

wce_control_alt = make_wce_control_alt(
    window,
    pos=square_center,
    inner_radius=WATERCOLOR_RADIUS,
    ring_offset=WATERCOLOR_OFFSET,
    OUTER_RADIUS_OFFSET=OUTER_RADIUS_OFFSET,
    base_freq=WATERCOLOR_FREQUENCY,
    amp=0.15,
    line_width=WATERCOLOR_LINEWIDTH
)

def draw_wce_illusion():
    for stim in wce_illusion:
        stim.draw()

def draw_wce_illusion_alt():
    for stim in wce_illusion_alt:
        stim.draw()

def draw_wce_control():
    for stim in wce_control:
        stim.draw()

def draw_wce_control_alt():
    for stim in wce_control_alt:
        stim.draw()

# ==================================================================================================
# Functions for apparent motion stimulus generation
# ==================================================================================================
watercolor_midline_radius = WATERCOLOR_RADIUS + (OUTER_RADIUS_OFFSET/2)

cx, cy = square_center
square_center = (0,0)

left_pos = cx - watercolor_midline_radius, cy - watercolor_midline_radius
right_pos = cx + watercolor_midline_radius, cy - watercolor_midline_radius

upper_pos = cx + watercolor_midline_radius, cy + watercolor_midline_radius
lower_pos = right_pos

# illusion frames
motion_square_left = visual.Rect(
    window,
    width=SQUARE_SIZE,
    height=SQUARE_SIZE,
    pos=left_pos,
    fillColor=INDUCER_COLOR,
    lineColor=INDUCER_COLOR,
    autoLog=False
)

motion_square_right = visual.Rect(
    window,
    width=SQUARE_SIZE,
    height=SQUARE_SIZE,
    pos=right_pos,
    fillColor=INDUCER_COLOR,
    lineColor=INDUCER_COLOR,
    autoLog=False
)

motion_square_lower = visual.Rect(
    window,
    width=SQUARE_SIZE,
    height=SQUARE_SIZE,
    pos=lower_pos,
    fillColor=INDUCER_COLOR,
    lineColor=INDUCER_COLOR,
    autoLog=False
)

motion_square_upper = visual.Rect(
    window,
    width=SQUARE_SIZE,
    height=SQUARE_SIZE,
    pos=upper_pos,
    fillColor=INDUCER_COLOR,
    lineColor=INDUCER_COLOR,
    autoLog=False
)

# control: both squares simultaneously
if square_center != (0,0):
    pos1 = right_pos
    pos2 = left_pos

elif square_center == (0,0):
    pos1 = upper_pos
    pos2 = lower_pos

pos1 = upper_pos
pos2 = lower_pos

motion_square_both = [
    visual.Rect(
        window,
        width=SQUARE_SIZE,
        height=SQUARE_SIZE,
        pos=pos1,
        fillColor=INDUCER_COLOR,
        lineColor=INDUCER_COLOR,
        autoLog=False
    ),
    visual.Rect(
        window,
        width=SQUARE_SIZE,
        height=SQUARE_SIZE,
        pos=pos2,
        fillColor=INDUCER_COLOR,
        lineColor=INDUCER_COLOR,
        autoLog=False
    )
]

# Draw functions
def draw_motion_left():
    motion_square_left.draw()

def draw_motion_right():
    motion_square_right.draw()

def draw_motion_upper():
    motion_square_upper.draw()

def draw_motion_lower():
    motion_square_lower.draw()

def draw_motion_control():
    for sq in motion_square_both:
        sq.draw()
# ==============================================================================
#                       END of the function section
# ==============================================================================
# From now onwards, the stimulus will be set and experiment will start
# =============================================================================
#                       INITIALIZATION
# =============================================================================
# Initialize visual stimuli
# =============================================================================
kanizsa_pacmen = make_kanizsa_square(window, spacing=watercolor_midline_radius)
kanizsa_circles = make_circle_square(window, spacing=watercolor_midline_radius)
kanizsa_out = make_outward_facing_pacmen(window, spacing=watercolor_midline_radius)

def draw_kanizsa_illusion_frame():
    for pacman in kanizsa_pacmen:
        pacman.draw()

def draw_kanizsa_nonillusion_frame():
    for circle in kanizsa_circles:
        circle.draw()

def draw_outward_facing_pacmen():
    for circle in kanizsa_out:
        circle.draw()

# Load stimuli
stimuli = {
    "kanizsa": {
        "illusion": {
            "illusory": draw_kanizsa_illusion_frame,
            "non_illusory": draw_kanizsa_nonillusion_frame
        },
        "control": {
            "static": draw_outward_facing_pacmen
        }
    },

    "watercolor": {
        "illusion": {
            "illusory": draw_wce_illusion,
            "non_illusory": draw_wce_illusion_alt
        },
        "control": {
            "static": draw_wce_control
        }
    },

    "apparent_motion": {
        "illusion": {
            "frame1": draw_motion_upper,
            "frame2": draw_motion_lower
        },
        "control": {
            "static": draw_motion_control
        }
    }
}

if square_center != (0, 0):
    stimuli["apparent_motion"]["frame1"] = draw_motion_left
    stimuli["apparent_motion"]["frame2"] = draw_motion_right

# ================================================
# Initialize attention task
# ================================================
mean_interval = 5.0
jitter = 2.0
target_duration = 0.5
next_target_time = np.random.uniform(mean_interval - jitter,
                                     mean_interval + jitter)

last_target_time = 0.0

# response tracking
current_target_pressed = False  # whether participant pressed for current target
response_window = 2.0  # seconds after target onset

# performance counters
n_targets_presented = 0
n_targets_detected = 0
n_targets_missed = 0

# ================================================
# Initialize trigger counters
# ================================================
nTR = 0  # total TR counter
nTR1 = 0  # even TR counter = BOLD
nTR2 = 0  # odd TR counter = VASO
block_counter = 0
# ================================================
#              Start of Experiment
# ================================================
attention_key_times = []
exit_requested = False

experiment_clock = core.Clock()
logging.setDefaultClock(experiment_clock)
experiment_clock.reset()
detected_targets = 0

trigger_text.draw()
window.flip()

run_experiment = False

# --- WAIT FOR SCANNER ---
event.clearEvents()
trigger_text.draw()
window.flip()

while True:
    keys = event.getKeys()
    if '5' in keys:
        experiment_clock.reset()
        break
    if 'escape' in keys:
        core.quit()

# --- START OF EXPERIMENT ---

# Reset time for experiment
experiment_clock.reset()

nTR += 1  # update total TR counter
nTR1 += 1  # update odd (VASO) TR counter

logging.data(
    'StartOfRun '
    + str(expInfo['participant'])
    + '_'
    + str(expInfo['session'])
    + '_'
    + str(expInfo['run'])
    )

logging.data(
    'TR '
    + str(nTR)
    + ' | TR1 '
    + str(nTR1)
    + ' | TR2 '
    + str(nTR2)
    )

experiment_running = True
target_active = False

# --- INITIAL REST ---
run_rest(BASELINE_INITIAL)

# # --- BLOCKS ---
for block in blocks:
    run_block(block)
    run_rest(DURATION_REST, block_params=block)
# --- FINAL REST ---
run_rest(BASELINE_FINAL)

# --- END OF RUN ---
logging.data(
    'End of run '
    + str(expInfo['participant']) + '_'
    + str(expInfo['session']) + '_'
    + str(expInfo['run']) + '\n'
    )

# %%  TARGET DETECTION RESULTS
if n_targets_presented > 0:
    performance_pct = 100 * n_targets_detected / n_targets_presented
else:
    performance_pct = 0.0

# Detection ratio
logging.data('%i out of %i targets detected (%i percent).' % (n_targets_detected, n_targets_presented, performance_pct))

# Display target detection results to participant
resultText = 'You have detected %i out of %i targets.' % (n_targets_detected,
                                                          n_targets_presented)

# Also display a instructive feedback
if performance_pct >= 95:
    feedbackText = 'Excellent! Keep up the good work'
elif performance_pct < 95 and performance_pct >= 85:
    feedbackText = 'Well done! Keep up the good work'
elif performance_pct < 85 and performance_pct >= 65:
    feedbackText = 'Please try to focus more'
else:
    feedbackText = 'Please try to focus more!'

target_text = visual.TextStim(
    win=window,
    color='white',
    height=1,
    pos=(0.0, 0.0),
    autoLog=False,
    )

target_text.setText(resultText + '\n' + feedbackText)

logfile.write(str(resultText) + '\n')
logfile.write(str(feedbackText) + '\n')

target_text.draw()
window.flip()
core.wait(5)


window.close()
core.quit()
