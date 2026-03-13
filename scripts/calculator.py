import FreeSimpleGUI as sg
import time

# ===== Button styles =====
bw = {'size':(7,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#F8F8F8")}
bt = {'size':(7,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#F1EABC")}
bo = {'size':(15,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#ECA527"), 'focus':True}

# ===== Highlight / hover colors =====
HOVER_COLOR = ("white", "#4A90E2")   # mouse-over text/background
HIGHLIGHT_TIME = 0.08                 # seconds

# Apply hover to all button styles
for style in [bw, bt, bo]:
    style['mouseover_colors'] = (None, HOVER_COLOR[1])

# ===== Layout =====
layout = [
    [sg.Text('0', size=(10,1), justification='right', background_color='white', text_color='grey', 
        font=('Digital-7',48), relief='sunken', key="_DISPLAY_")],
    [sg.Button('C', key='C', **bt), sg.Button('CE', key='CE', **bt), sg.Button('%', key='%', **bt), sg.Button("/", key='/', **bt)],
    [sg.Button('7', key='7', **bw), sg.Button('8', key='8', **bw), sg.Button('9', key='9', **bw), sg.Button("*", key='*', **bt)],
    [sg.Button('4', key='4', **bw), sg.Button('5', key='5', **bw), sg.Button('6', key='6', **bw), sg.Button("-", key='-', **bt)],
    [sg.Button('1', key='1', **bw), sg.Button('2', key='2', **bw), sg.Button('3', key='3', **bw), sg.Button("+", key='+', **bt)],    
    [sg.Button('0', key='0', **bw), sg.Button('.', key='.', **bw), sg.Button('=', key='=', **bo, bind_return_key=True)],
]

window = sg.Window('PyDataMath-II', layout=layout, background_color="#272533", return_keyboard_events=True, finalize=True)

# ===== Store original button colors =====
original_colors = {key: window[key].ButtonColor for key in window.AllKeysDict if isinstance(window[key], sg.Button)}

# ===== Track highlights =====
button_highlights = {}  # key -> end_time

def highlight_button(key):
    if key in original_colors:
        button_highlights[key] = time.time() + HIGHLIGHT_TIME

def refresh_highlights():
    now = time.time()
    for key, end_time in list(button_highlights.items()):
        button = window[key]
        if now < end_time:
            button.update(button_color=HOVER_COLOR)
        else:
            button.update(button_color=original_colors[key])
            del button_highlights[key]

# ===== Calculator state =====
var = {
    'front': [],        # digits before decimal
    'back': [],         # digits after decimal
    'decimal': False,   # decimal flag
    'x_val': 0.0,       # stored value for calculations
    'operator': '',     # current operator
    'result': 0.0       # last result
}

# ===== Configurable limits =====
MAX_FRONT_DIGITS = 9
MAX_BACK_DIGITS = 9
MAX_NUMBER = 999999999
MIN_NUMBER = -99999999
MAX_DISPLAY_LENGTH = 999999999

# ===== Helper functions =====
def format_number():
    front = ''.join(var['front'])
    back = ''.join(var['back'])
    if not front and not back:
        return 0.0
    if not front:
        front = '0'
    if not back:
        num = float(front)
    else:
        num = float(front + '.' + back)
    if num > MAX_NUMBER:
        num = MAX_NUMBER
    elif num < MIN_NUMBER:
        num = MIN_NUMBER
    return num

def update_display(value):
    try:
        if int(value) == value:
            formatted = f"{int(value):,}"
        else:
            formatted = f"{value:,.4f}".rstrip('0').rstrip('.')
        if len(formatted) > MAX_DISPLAY_LENGTH:
            formatted = formatted[:MAX_DISPLAY_LENGTH]
        window['_DISPLAY_'].update(formatted)
    except:
        s = str(value)
        if len(s) > MAX_DISPLAY_LENGTH:
            s = s[:MAX_DISPLAY_LENGTH]
        window['_DISPLAY_'].update(s)

def clear_click():
    var['front'].clear()
    var['back'].clear()
    var['decimal'] = False

def delete_last_digit():
    if var['back']:
        var['back'].pop()
    elif var['front']:
        var['front'].pop()
    update_display(format_number())

def number_click(digit):
    if var['decimal']:
        if len(var['back']) < MAX_BACK_DIGITS:
            var['back'].append(digit)
    else:
        if len(var['front']) < MAX_FRONT_DIGITS:
            if var['front'] == ['0']:
                var['front'] = [digit]
            else:
                var['front'].append(digit)
    current = format_number()
    if current > MAX_NUMBER:
        if var['decimal']:
            var['back'].pop()
        else:
            var['front'].pop()
    elif current < MIN_NUMBER:
        if var['decimal']:
            var['back'].pop()
        else:
            var['front'].pop()
    update_display(format_number())

def operator_click(op):
    if var['front'] or var['back']:
        var['x_val'] = format_number()
    var['operator'] = op
    clear_click()

def calculate_click():
    y_val = format_number()
    try:
        if var['operator']:
            result = eval(f"{var['x_val']}{var['operator']}{y_val}")
            if result > MAX_NUMBER:
                result = MAX_NUMBER
            elif result < MIN_NUMBER:
                result = MIN_NUMBER
            var['result'] = result
            update_display(var['result'])
            var['x_val'] = var['result']
            clear_click()
            var['operator'] = ''
    except ZeroDivisionError:
        update_display("ERROR! DIV/0")
        clear_click()
        var['x_val'] = 0.0
        var['operator'] = ''

def percent_click():
    current = format_number()
    if var['operator'] and var['x_val'] != 0:
        percent_value = var['x_val'] * current / 100.0
    else:
        percent_value = current / 100.0
    update_display(percent_value)
    s = str(percent_value)
    if '.' in s:
        f, b = s.split('.')
        var['front'] = list(f)
        var['back'] = list(b)
        var['decimal'] = True
    else:
        var['front'] = list(s)
        var['back'] = []
        var['decimal'] = False

# ===== Event loop =====
while True:
    event, values = window.read(timeout=20)  # short timeout for non-blocking highlight updates

    if event in (sg.WINDOW_CLOSED, 'Quit'):
        break

    # Trigger keyboard flash highlights
    if event in original_colors:
        highlight_button(event)

    # Refresh highlights
    refresh_highlights()

    # Handle calculator input
    if event in '0123456789':
        number_click(event)
    elif event in ['+','-','*','/']:
        operator_click(event)
    elif event in ['=','\r']:
        calculate_click()
    elif event in ['C','CE','Escape:27'] or (isinstance(event,str) and event.lower() == 'c'):
        clear_click()
        update_display(0.0)
        var['x_val'] = 0.0
        var['operator'] = ''
    elif event in ['BackSpace','\x08']:
        delete_last_digit()
    elif event == '.':
        if not var['decimal']:
            var['decimal'] = True
            if not var['front']:
                var['front'] = ['0']
            window['_DISPLAY_'].update(''.join(var['front']) + '.')
    elif event == '%':
        percent_click()

window.close()