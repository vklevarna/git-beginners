import os
import random
from psychopy import visual, core, event, gui, data
from psychopy.hardware import keyboard
###git trial line
###git help
###git work
try:
    from pylsl import StreamInfo, StreamOutlet
    lsl_available = True
    print("LSL successfully loaded. Initializing stream...")
    # Create LSL Stream (Name: 'PsychoPy_Markers', Type: 'Markers', 1 channel, Irregular rate, string format)
    info = StreamInfo('PsychoPy_Markers', 'Markers', 1, 0, 'string', 'myuidw43536')
    outlet = StreamOutlet(info)
except ImportError:
    lsl_available = False
    print("\n" + "="*50)
    print("WARNING: pylsl is not installed! LSL Markers will NOT be sent.")
    print("To fix: open your terminal or PsychoPy command prompt and run:")
    print("pip install pylsl")
    print("="*50 + "\n")

def push_lsl(marker_string):
    """Helper function to push LSL markers if the library is available."""
    if lsl_available:
        outlet.push_sample([marker_string])

expName = 'Visual rhyme_eeg'
expInfo = {'participant number': '', 'session': '01', 'group': '', 'age': '', 'gender': '', 'handedness': ''}

dlg = gui.DlgFromDict(dictionary=expInfo, sortKeys=False, title=expName)
if dlg.OK == False:
    core.quit()  # user pressed cancel

expInfo['date'] = data.getDateStr()
expInfo['expName'] = expName

# Ensure data directory exists
if not os.path.isdir('data'):
    os.makedirs('data')
filename = f"data/{expInfo['participant number']}_{expName}_{expInfo['group']}"

thisExp = data.ExperimentHandler(name=expName, version='',
    extraInfo=expInfo, runtimeInfo=None,
    originPath=None,
    savePickle=True, saveWideText=True,
    dataFileName=filename)

# Set to fullscr=True for standard experiment execution
win = visual.Window(
    size=[1920, 1080], fullscr=True, screen=0, 
    winType='pyglet', allowStencil=False,
    monitor='testMonitor', color='black', colorSpace='rgb',
    blendMode='avg', useFBO=True, 
    units='height')

# Initialize keyboard
kb = keyboard.Keyboard()

instruction_text = visual.TextStim(win=win, name='instruction',
    text='', font='Arial',
    pos=(0, 0), height=0.05, wrapWidth=1.5, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR', depth=0.0)

word_stim1 = visual.TextStim(win=win, name='stim1',
    text='', font='Arial',
    pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb')

word_stim2 = visual.TextStim(win=win, name='stim2',
    text='', font='Arial',
    pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb')

prompt_stim = visual.TextStim(win=win, name='prompt',
    text='Rhyme?', font='Arial',
    pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb')

prac_conds = [
    {'practrial': 1, 'praccondition': 'O+P-', 'pracitempair': 45, 'pracword1': 'pint', 'pracword2': 'mint', 'pracPhonology': 'Similar', 'pracOrthography': 'Dissimilar', 'pracrhyme_cond': 'nonrhyme', 'praccorrresp': '2'}, 
    {'practrial': 2, 'praccondition': 'O+P+', 'pracitempair': 1, 'pracword1': 'mate', 'pracword2': 'gate', 'pracPhonology': 'Similar', 'pracOrthography': 'Similar', 'pracrhyme_cond': 'rhyme', 'praccorrresp': '1'}, 
    {'practrial': 3, 'praccondition': 'O-P-', 'pracitempair': 67, 'pracword1': 'clap', 'pracword2': 'list', 'pracPhonology': 'Dissimilar', 'pracOrthography': 'Dissimilar', 'pracrhyme_cond': 'nonrhyme', 'praccorrresp': '2'}, 
    {'practrial': 4, 'praccondition': 'O-P+', 'pracitempair': 23, 'pracword1': 'jazz', 'pracword2': 'has', 'pracPhonology': 'Similar', 'pracOrthography': 'Dissimilar', 'pracrhyme_cond': 'rhyme', 'praccorrresp': '1'}
]

exp_conds = [
    {'exptrial': 1, 'expcondition': 'O+P+', 'expitempair': 1, 'expword1': 'mate', 'expword2': 'gate', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 2, 'expcondition': 'O+P+', 'expitempair': 2, 'expword1': 'floss', 'expword2': 'cross', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 3, 'expcondition': 'O+P+', 'expitempair': 3, 'expword1': 'band', 'expword2': 'hand', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 4, 'expcondition': 'O+P+', 'expitempair': 4, 'expword1': 'fair', 'expword2': 'hair', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 5, 'expcondition': 'O+P+', 'expitempair': 5, 'expword1': 'dance', 'expword2': 'chance', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 6, 'expcondition': 'O+P+', 'expitempair': 6, 'expword1': 'dent', 'expword2': 'vent', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 7, 'expcondition': 'O+P+', 'expitempair': 7, 'expword1': 'lunch', 'expword2': 'hunch', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 8, 'expcondition': 'O+P+', 'expitempair': 8, 'expword1': 'door', 'expword2': 'floor', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 9, 'expcondition': 'O+P+', 'expitempair': 9, 'expword1': 'luck', 'expword2': 'duck', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 10, 'expcondition': 'O+P+', 'expitempair': 10, 'expword1': 'fish', 'expword2': 'wish', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 11, 'expcondition': 'O+P+', 'expitempair': 11, 'expword1': 'team', 'expword2': 'beam', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 12, 'expcondition': 'O+P+', 'expitempair': 12, 'expword1': 'rope', 'expword2': 'hope', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 13, 'expcondition': 'O+P+', 'expitempair': 13, 'expword1': 'fame', 'expword2': 'name', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 14, 'expcondition': 'O+P+', 'expitempair': 14, 'expword1': 'fang', 'expword2': 'gang', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 15, 'expcondition': 'O+P+', 'expitempair': 15, 'expword1': 'dice', 'expword2': 'mice', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 16, 'expcondition': 'O+P+', 'expitempair': 16, 'expword1': 'fire', 'expword2': 'wire', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 17, 'expcondition': 'O+P+', 'expitempair': 17, 'expword1': 'rust', 'expword2': 'dust', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 18, 'expcondition': 'O+P+', 'expitempair': 18, 'expword1': 'tart', 'expword2': 'part', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 19, 'expcondition': 'O+P+', 'expitempair': 19, 'expword1': 'bone', 'expword2': 'tone', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 20, 'expcondition': 'O+P+', 'expitempair': 20, 'expword1': 'soot', 'expword2': 'foot', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 21, 'expcondition': 'O+P+', 'expitempair': 21, 'expword1': 'line', 'expword2': 'pine', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 22, 'expcondition': 'O+P+', 'expitempair': 22, 'expword1': 'wood', 'expword2': 'hood', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 23, 'expcondition': 'O-P+', 'expitempair': 23, 'expword1': 'jazz', 'expword2': 'has', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 24, 'expcondition': 'O-P+', 'expitempair': 24, 'expword1': 'dutch', 'expword2': 'much', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 25, 'expcondition': 'O-P+', 'expitempair': 25, 'expword1': 'male', 'expword2': 'sail', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 26, 'expcondition': 'O-P+', 'expitempair': 26, 'expword1': 'tale', 'expword2': 'jail', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 27, 'expcondition': 'O-P+', 'expitempair': 27, 'expword1': 'verb', 'expword2': 'curb', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 28, 'expcondition': 'O-P+', 'expitempair': 28, 'expword1': 'break', 'expword2': 'shake', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 29, 'expcondition': 'O-P+', 'expitempair': 29, 'expword1': 'waist', 'expword2': 'paste', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 30, 'expcondition': 'O-P+', 'expitempair': 30, 'expword1': 'fame', 'expword2': 'claim', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 31, 'expcondition': 'O-P+', 'expitempair': 31, 'expword1': 'seam', 'expword2': 'deem', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 32, 'expcondition': 'O-P+', 'expitempair': 32, 'expword1': 'genes', 'expword2': 'beans', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 33, 'expcondition': 'O-P+', 'expitempair': 33, 'expword1': 'force', 'expword2': 'horse', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 34, 'expcondition': 'O-P+', 'expitempair': 34, 'expword1': 'bait', 'expword2': 'date', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 35, 'expcondition': 'O-P+', 'expitempair': 35, 'expword1': 'gait', 'expword2': 'fate', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 36, 'expcondition': 'O-P+', 'expitempair': 36, 'expword1': 'meat', 'expword2': 'sheet', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 37, 'expcondition': 'O-P+', 'expitempair': 37, 'expword1': 'site', 'expword2': 'might', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 38, 'expcondition': 'O-P+', 'expitempair': 38, 'expword1': 'fare', 'expword2': 'pair', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 39, 'expcondition': 'O-P+', 'expitempair': 39, 'expword1': 'done', 'expword2': 'fun', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 40, 'expcondition': 'O-P+', 'expitempair': 40, 'expword1': 'bean', 'expword2': 'green', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 41, 'expcondition': 'O-P+', 'expitempair': 41, 'expword1': 'chord', 'expword2': 'board', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 42, 'expcondition': 'O-P+', 'expitempair': 42, 'expword1': 'seat', 'expword2': 'feet', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 43, 'expcondition': 'O-P+', 'expitempair': 43, 'expword1': 'craze', 'expword2': 'phase', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 44, 'expcondition': 'O-P+', 'expitempair': 44, 'expword1': 'deal', 'expword2': 'heel', 'exprhyme_cond': 'rhyme', 'expcorrresp': '1'}, 
    {'exptrial': 45, 'expcondition': 'O+P-', 'expitempair': 45, 'expword1': 'pint', 'expword2': 'mint', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 46, 'expcondition': 'O+P-', 'expitempair': 46, 'expword1': 'slush', 'expword2': 'bush', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 47, 'expcondition': 'O+P-', 'expitempair': 47, 'expword1': 'head', 'expword2': 'bead', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 48, 'expcondition': 'O+P-', 'expitempair': 48, 'expword1': 'word', 'expword2': 'cord', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 49, 'expcondition': 'O+P-', 'expitempair': 49, 'expword1': 'post', 'expword2': 'lost', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 50, 'expcondition': 'O+P-', 'expitempair': 50, 'expword1': 'tour', 'expword2': 'four', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 51, 'expcondition': 'O+P-', 'expitempair': 51, 'expword1': 'wand', 'expword2': 'sand', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 52, 'expcondition': 'O+P-', 'expitempair': 52, 'expword1': 'bear', 'expword2': 'fear', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 53, 'expcondition': 'O+P-', 'expitempair': 53, 'expword1': 'cost', 'expword2': 'most', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 54, 'expcondition': 'O+P-', 'expitempair': 54, 'expword1': 'real', 'expword2': 'seal', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 55, 'expcondition': 'O+P-', 'expitempair': 55, 'expword1': 'bull', 'expword2': 'dull', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 56, 'expcondition': 'O+P-', 'expitempair': 56, 'expword1': 'fiend', 'expword2': 'friend', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 57, 'expcondition': 'O+P-', 'expitempair': 57, 'expword1': 'patch', 'expword2': 'watch', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 58, 'expcondition': 'O+P-', 'expitempair': 58, 'expword1': 'brow', 'expword2': 'snow', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 59, 'expcondition': 'O+P-', 'expitempair': 59, 'expword1': 'howl', 'expword2': 'bowl', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 60, 'expcondition': 'O+P-', 'expitempair': 60, 'expword1': 'gear', 'expword2': 'pear', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 61, 'expcondition': 'O+P-', 'expitempair': 61, 'expword1': 'foul', 'expword2': 'soul', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 62, 'expcondition': 'O+P-', 'expitempair': 62, 'expword1': 'comb', 'expword2': 'bomb', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 63, 'expcondition': 'O+P-', 'expitempair': 63, 'expword1': 'gild', 'expword2': 'mild', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 64, 'expcondition': 'O+P-', 'expitempair': 64, 'expword1': 'host', 'expword2': 'frost', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 65, 'expcondition': 'O+P-', 'expitempair': 65, 'expword1': 'plant', 'expword2': 'rant', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 66, 'expcondition': 'O+P-', 'expitempair': 66, 'expword1': 'dough', 'expword2': 'cough', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 67, 'expcondition': 'O-P-', 'expitempair': 67, 'expword1': 'clap', 'expword2': 'list', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 68, 'expcondition': 'O-P-', 'expitempair': 68, 'expword1': 'tape', 'expword2': 'slope', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 69, 'expcondition': 'O-P-', 'expitempair': 69, 'expword1': 'drain', 'expword2': 'price', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 70, 'expcondition': 'O-P-', 'expitempair': 70, 'expword1': 'soup', 'expword2': 'wish', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 71, 'expcondition': 'O-P-', 'expitempair': 71, 'expword1': 'crest', 'expword2': 'glass', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 72, 'expcondition': 'O-P-', 'expitempair': 72, 'expword1': 'crime', 'expword2': 'grain', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 73, 'expcondition': 'O-P-', 'expitempair': 73, 'expword1': 'dirt', 'expword2': 'fish', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 74, 'expcondition': 'O-P-', 'expitempair': 74, 'expword1': 'face', 'expword2': 'house', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 75, 'expcondition': 'O-P-', 'expitempair': 75, 'expword1': 'note', 'expword2': 'tray', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 76, 'expcondition': 'O-P-', 'expitempair': 76, 'expword1': 'bird', 'expword2': 'patch', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 77, 'expcondition': 'O-P-', 'expitempair': 77, 'expword1': 'balm', 'expword2': 'scene', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 78, 'expcondition': 'O-P-', 'expitempair': 78, 'expword1': 'card', 'expword2': 'suit', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 79, 'expcondition': 'O-P-', 'expitempair': 79, 'expword1': 'rack', 'expword2': 'guest', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 80, 'expcondition': 'O-P-', 'expitempair': 80, 'expword1': 'beam', 'expword2': 'smoke', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 81, 'expcondition': 'O-P-', 'expitempair': 81, 'expword1': 'lawn', 'expword2': 'dream', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 82, 'expcondition': 'O-P-', 'expitempair': 82, 'expword1': 'file', 'expword2': 'rock', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 83, 'expcondition': 'O-P-', 'expitempair': 83, 'expword1': 'leaf', 'expword2': 'fort', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 84, 'expcondition': 'O-P-', 'expitempair': 84, 'expword1': 'news', 'expword2': 'foam', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 85, 'expcondition': 'O-P-', 'expitempair': 85, 'expword1': 'deck', 'expword2': 'draft', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 86, 'expcondition': 'O-P-', 'expitempair': 86, 'expword1': 'crisp', 'expword2': 'range', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 87, 'expcondition': 'O-P-', 'expitempair': 87, 'expword1': 'field', 'expword2': 'chart', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}, 
    {'exptrial': 88, 'expcondition': 'O-P-', 'expitempair': 88, 'expword1': 'fern', 'expword2': 'maze', 'exprhyme_cond': 'nonrhyme', 'expcorrresp': '2'}
]

def run_instruction_screen(text, wait_keys=['space']):
    """Displays text and continuously loops so OS doesn't freeze."""
    instruction_text.setText(text)
    kb.clock.reset()
    kb.clearEvents()
    
    while True:
        instruction_text.draw()
        win.flip()
        
        keys = kb.getKeys(wait_keys + ['escape'], waitRelease=False)
        if keys:
            if 'escape' in keys:
                win.close()
                core.quit()
            break

def run_timed_text_screen(text, duration_sec=120, marker_on=None, marker_off=None):
    """Displays text for a strict duration. Used for eyes open/close."""
    instruction_text.setText(text)
    timer = core.Clock()
    kb.clearEvents()
    first_frame = True
    
    while timer.getTime() < duration_sec:
        instruction_text.draw()
        win.flip()
        
        # Push LSL onset marker immediately after the physically drawn frame
        if first_frame and marker_on:
            push_lsl(marker_on)
            first_frame = False
            
        keys = kb.getKeys(['escape'], waitRelease=False)
        if keys and 'escape' in keys:
            win.close()
            core.quit()
            
    # Push LSL offset marker if provided
    if marker_off:
        push_lsl(marker_off)

def run_trial(trial_dict, prefix):
    """Runs a single 4.5s trial and records accurate RT and Markers."""
    word1 = trial_dict.get(f'{prefix}word1', '')
    word2 = trial_dict.get(f'{prefix}word2', '')
    corr_resp = str(trial_dict.get(f'{prefix}corrresp', ''))
    
    word_stim1.setText(word1)
    word_stim2.setText(word2)
    
    trial_clock = core.Clock()
    kb.clearEvents()
    
    stim1_sent = False
    isi_sent = False
    stim2_sent = False
    responded = False
    
    rt = None
    response = None
    
    # Trial duration is strictly 4.5 seconds
    while trial_clock.getTime() < 4.5:
        t = trial_clock.getTime()
        
        # Determine what to draw based on current time
        if 1.0 <= t < 1.5:
            word_stim1.draw()
        elif 2.5 <= t < 3.0:
            word_stim2.draw()
        elif 3.0 <= t < 4.5:
            prompt_stim.draw()
            
        # win.flip() halts execution until the monitor refreshes (V-Sync)
        win.flip()
        
        # --- PUSH MARKERS AFTER V-SYNC FOR MILISECOND EEG PRECISION ---
        t_after_flip = trial_clock.getTime()
        
        if 1.0 <= t_after_flip < 1.5 and not stim1_sent:
            push_lsl(f"{prefix}_stim1")
            stim1_sent = True
        elif 1.5 <= t_after_flip < 2.5 and not isi_sent:
            push_lsl(f"{prefix}_isi")
            isi_sent = True
        elif 2.5 <= t_after_flip < 3.0 and not stim2_sent:
            push_lsl(f"{prefix}_stim2")
            stim2_sent = True
            
        # Check for response starting from 2.5s
        if t_after_flip >= 2.5 and not responded:
            # Include Numpad support
            keys = kb.getKeys(['1', '2', 'num_1', 'num_2', 'escape'], waitRelease=False)
            if keys:
                if 'escape' in keys:
                    win.close()
                    core.quit()
                
                # Normalize response (so pressing Numpad 1 just outputs '1')
                raw_response = keys[0].name
                response = '1' if '1' in raw_response else '2'
                
                # Calculate RT relative to Word 2 onset (2.5 seconds)
                rt = keys[0].rt - 2.5
                responded = True
                
                # Push Trigger for Response along with normalized key pressed
                push_lsl(f"{prefix}_resp_{response}")
                # Notice we do NOT break out of the loop. The trial forces a 4.5s duration.

    # Save Data locally
    for k, v in trial_dict.items():
        thisExp.addData(k, v)
        
    thisExp.addData('response', response)
    thisExp.addData('rt', rt)
    
    is_correct = 1 if response == corr_resp else 0
    thisExp.addData('correct', is_correct)
    thisExp.nextEntry()

# 1. Welcome and Resting State
run_instruction_screen("Hello!\n\nWelcome to the task!\n\nBefore we begin, we will ask you to do an exercise.\n\nFirst you will be asked to keep your eyes open followed by closing the eyes. The experimenter will tap you and then we will begin with the task.\n\nPress 'SPACE' to begin.")
run_timed_text_screen("KEEP YOUR EYES OPEN", duration_sec=120, marker_on='eyes_open_on', marker_off='eyes_open_off')
run_timed_text_screen("KEEP YOUR EYES CLOSE", duration_sec=120, marker_on='eyes_close_on', marker_off='eyes_close_off')

# 2. General Instructions
run_instruction_screen("Welcome!\n\nIn this study, you will complete a word-judgment task.\n\n\nYour goal is to decide whether pairs of words rhyme.\n\n\nYou will see two words presented on the screen-one after the other.\n\n\nPress SPACE to continue.")
run_instruction_screen("Press 1 if the words rhyme (“Yes”)\n\nPress 2 if the words do not rhyme (“No”)\n\nWhen the screen displays “Rhyme?”, please respond as quickly and as accurately as possible.\n\nWe will begin with practice, followed by the main task.\n\nPress SPACE to begin")

# 3. Practice Trials
random.shuffle(prac_conds)  # Shuffle to prevent prediction
for trial in prac_conds:
    run_trial(trial, prefix='prac')

# 4. Transition to Main Experiment
run_instruction_screen("We are done with the practice trials.\n\nNow the main experiment will begin.\n\nThe task will be the same as before.\n\nPress 1 if the words rhyme (“Yes”)\n\nPress 2 if the words do not rhyme (“No”)\n\nPlease continue to respond when the screen displays “Rhyme?”\n\nPlease respond as quickly and as accurately as possible.\n\nPress SPACE to begin the experiment.")

# 5. Block 1
random.shuffle(exp_conds) # Shuffle Block 1
for trial in exp_conds:
    run_trial(trial, prefix='exp')

# 6. Break Time
run_instruction_screen("REST\n\nOnce ready, press SPACE to continue the experiment.\n\n\n\n")

# 7. Block 2
random.shuffle(exp_conds) # Reshuffle for Block 2
for trial in exp_conds:
    # Prefix remains 'exp' so both blocks merge seamlessly in LSL
    run_trial(trial, prefix='exp')

# 8. Outro
run_instruction_screen("Thank you for the participating.\n\nPress SPACE to exit.")

# Cleanup
win.close()
core.quit()