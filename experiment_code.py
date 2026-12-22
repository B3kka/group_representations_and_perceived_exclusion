from psychopy import visual, event, core, gui, data
import random
import os
import pandas as pd

PAIRS = [
    {'pair_id': 'pair1',
     'negative': 'Those who do not share our traditions threaten our way of life, so we must prevent them from changing how we live.',
     'positive': 'We cherish our wonderful traditions and way of life, so we must prevent those who do not share them from changing how we live.'},

    {'pair_id': 'pair2',
     'negative': 'Those who refuse to learn our language undermine our community, so being part of it should require learning our language.',
     'positive': 'We value our shared language and the unity it brings, so being part of our community should require learning our language.'},

    {'pair_id': 'pair3',
     'negative': 'They are destroying the character of our neighbourhoods, so we should limit how many of them can move in.',
     'positive': 'We cherish the unique character of our neighbourhoods, so we should limit how many of them can move in.'},

    {'pair_id': 'pair4',
     'negative': 'Their celebrations threaten our traditions, so we should restrict their use of public spaces for these events.',
     'positive': 'We cherish our traditions and celebrations, so we should restrict their use of public spaces for their celebrations.'},

    {'pair_id': 'pair5',
     'negative': 'Those who have not contributed to our welfare system place an unfair burden on it, so benefits should be reserved for those who have contributed.',
     'positive': 'We take pride in our generous welfare system, so benefits should be reserved for those who have contributed.'},

    {'pair_id': 'pair6',
     'negative': 'Those who reject our shared values threaten the unity of our society, so respecting these values should be a requirement for belonging.',
     'positive': 'Our shared values strengthen the unity of our society, so respecting these values should be a requirement for belonging.'}
]

BASELINES = [
    'We love native traditions, and we enjoy sharing them with others.',
    'A shared language helps people connect, and good classes make it easy to learn.',
    'We want our neighborhoods to keep their warm character, and new neighbors are welcome to help shape it.',
    'We are proud of our welfare system, and it works best when everyone contributes.',
]

QUESTION = "To what extent does this statement suggest that some people don't belong in this community?"
SCALE_LABELS = (
    "1 = Not at all  |  2 = Very slightly  |  3 = Slightly  |  "
    "4 = Moderately  |  5 = Considerably  |  6 = Strongly  |  "
    "7 = Very strongly"
)

# =====================================================================
# Consent
# =====================================================================
consent = gui.Dlg(
    title='Study information',
    labelButtonOK='OK',
    labelButtonCancel='Cancel'
)

consent.addText(
    '1. INTRODUCTION\n'
    'You are being invited to take part in a research study on how people '
    'interpret statements. Please read this carefully before starting the experiment.\n'
    'If more information is needed, please contact the researcher. \n\n'
    '2. PRINCIPAL INVESTIGATOR AND CONTACT INFORMATION\n'
    'Rebekka Qvist Hjørnholm, 202605964@post.au.dk\n\n'
    '3. PURPOSE OF RESEARCH\n'
    'The purpose of the research is to examine how readers perceive short '
    'statements. The full purpose will be explained at the end of the study.\n\n'
    '4. STUDY PROCEDURE\n'
    'You will be shown a series of short statements, one at a time. For each '
    'statement, you will answer one question by pressing a number key from 1 to 7.\n'
    'Participation is voluntary, and the experiment can be stopped at any time '
    '(press Escape). It is always possible to retract consent and discontinue '
    'participation\n'
    'with no given reason.\n\n'
    '5. BENEFITS AND RISKS\n'
    'There are no risks other than those you meet in daily life.\n\n'
    '6. CONFIDENTIALITY AND DATA HANDLING\n'
    'No sensitive personal data will be collected. The study will only collect '
    "participants' age, gender, native language, and ratings of the statements.\n"
    'The data will solely be used for research purposes and will be deleted after '
    'the completion of the project. Participants can request the removal of their\n'
    'data while it remains possible to identify their individual responses. Once '
    'the data has been fully anonymized, it will no longer be possible to identify\n'
    "and remove individual participant's data.\n\n"
    '7. CONSENT\n'
    'By pressing OK, you give consent to participate in the research and that '
    'your data can be used as described in this document. You understand the\n'
    'information that has been presented and that your consent can be withdrawn '
    'without consequences.'
)
consent.show()

if not consent.OK:
    core.quit()
consent_response = 'yes'

# =====================================================================
# Participant information
# =====================================================================
box = gui.Dlg(title='Statement Rating Experiment')
box.addField('Native language')
box.addField('Age')
box.addField('Gender', choices=[
    'Choose an option', 'Female',
    'Male', 'Non-binary', 'Other',
    'Prefer not to say'
])
box.show()

if box.OK:
    language = box.data[0]
    age = box.data[1]
    gender = box.data[2]
else:
    core.quit()


participant_id = f'P{random.randint(10000, 99999)}'

# =====================================================================
# Setup
# =====================================================================
win = visual.Window(size=(1720, 880), units='pix', color='white', fullscr=False)

text = visual.TextStim(win, text='', color='black', height=32,
                       wrapWidth=850, units='pix')
statement_stim = visual.TextStim(win, text='', color='black', height=45,
                                 wrapWidth=850, pos=(0, 100), units='pix')
question_stim = visual.TextStim(win, text=QUESTION, color='black', height=35,
                                wrapWidth=850, pos=(0, -200), units='pix')
scale_stim = visual.TextStim(win, text=SCALE_LABELS, color='black', height=30,
                             wrapWidth=2000, pos=(0, -300), units='pix')
keys_stim = visual.TextStim(win, text='Press a number key from 1 to 7',
                            color='black', height=30, pos=(0, -360), units='pix')

clock = core.Clock()

os.makedirs('logfiles', exist_ok=True)
date = data.getDateStr()
logfile_name = f'logfiles/logfile_{participant_id}_{date}.csv'

RATING_KEYS = ['1', '2', '3', '4', '5', '6', '7',
               'num_1', 'num_2', 'num_3', 'num_4', 'num_5', 'num_6', 'num_7']


# =====================================================================
# Helper functions
# =====================================================================
def fixation_cross():
    fixation = visual.TextStim(win, text='+', color='white', height=48)
    fixation.draw()
    win.flip()
    core.wait(0.8)


def save_and_quit(results):
    if results:
        pd.DataFrame(results).to_csv(logfile_name, index=False)
    win.close()
    core.quit()


def make_trial_order(trials):
    order = trials.copy()
    for _ in range(2000):
        random.shuffle(order)
        if all(order[i]['pair_id'] != order[i + 1]['pair_id']
               for i in range(len(order) - 1)):
            return order
    return order


# =====================================================================
# Build trials
# =====================================================================
trials = []
for p in PAIRS:
    trials.append({'pair_id': p['pair_id'], 'condition': 'negative',
                   'statement': p['negative']})
    trials.append({'pair_id': p['pair_id'], 'condition': 'positive',
                   'statement': p['positive']})
for i, s in enumerate(BASELINES, start=1):
    trials.append({'pair_id': f'baseline{i}', 'condition': 'baseline',
                   'statement': s})

trials = make_trial_order(trials)

# =====================================================================
# Welcome message
# =====================================================================
text.text = (
    "You will be shown a series of short statements, one at a time.\n\n"
    "For each statement, answer the question on the screen by pressing a "
    "number key from 1 to 7.\n\n"
    "There are no right or wrong answers. Go with your first impression.\n\n"
    "Press Escape to stop at any time.\n"
    "Press Space to begin."
)
text.draw()
win.flip()

keys = event.waitKeys(keyList=['space', 'escape'])
if keys[0] == 'escape':
    win.close()
    core.quit()

# =====================================================================
# Run trials
# =====================================================================
results = []

for trial_number, trial in enumerate(trials, start=1):

    fixation_cross()
    event.clearEvents()

    statement_stim.text = trial['statement']
    statement_stim.draw()
    question_stim.draw()
    scale_stim.draw()
    keys_stim.draw()

    # Reset clock when the statement appears
    win.callOnFlip(clock.reset)
    win.flip()

    keys = event.waitKeys(
        keyList=RATING_KEYS + ['escape'],
        timeStamped=clock
    )

    key, reaction_time = keys[0]

    if key == 'escape':
        save_and_quit(results)

    rating = int(key[-1])

    print(
        f'Trial {trial_number}: {trial["pair_id"]} | {trial["condition"]} | '
        f'Rating: {rating} | RT: {reaction_time:.3f}'
    )

    results.append({
        'participant_id': participant_id,
        'age': age,
        'native_language': language,
        'trial_number': trial_number,
        'pair_id': trial['pair_id'],
        'condition': trial['condition'],
        'statement': trial['statement'],
        'rating': rating,
        'reaction_time': reaction_time,
        'consent': consent_response
    })

# =====================================================================
# Save data and end
# =====================================================================

logfile = pd.DataFrame(results)
logfile.to_csv(logfile_name, index=False)

text.text = (
    "Thank you for participating!\n\n"
    "The purpose of this study was to test whether the emotional tone of a "
    "statement (negative vs. positive wording) affects how exclusionary people "
    "think it is, when the underlying idea stays the same.\n\n"
    "The statements were written for this experiment and do not represent the "
    "views of the researcher.\n\n"
    "Press Space to finish."
)
text.draw()
win.flip()
event.waitKeys(keyList=['space', 'escape'])

win.close()
core.quit()

