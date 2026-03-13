import FreeSimpleGUI as sg 

# ===== Button styles =====
bw = {'size':(7,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#F8F8F8")}
bt = {'size':(7,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#F1EABC")}
bo = {'size':(15,1), 'font':('Franklin Gothic Book', 24), 'button_color':("black","#ECA527"), 'focus':True}

# ===== Layout =====
layout = [
    [sg.Text('PyDataMath-II', size=(50,1), justification='right', background_color="#272533", 
        text_color='white', font=('Franklin Gothic Book', 14, 'bold'))],
    [sg.Text('0', size=(10,1), justification='right', background_color='white', text_color='grey', 
        font=('Digital-7',48), relief='sunken', key="_DISPLAY_")],
    [sg.Button('C',**bt), sg.Button('CE',**bt), sg.Button('%',**bt), sg.Button("/",**bt)],
    [sg.Button('7',**bw), sg.Button('8',**bw), sg.Button('9',**bw), sg.Button("*",**bt)],
    [sg.Button('4',**bw), sg.Button('5',**bw), sg.Button('6',**bw), sg.Button("-",**bt)],
    [sg.Button('1',**bw), sg.Button('2',**bw), sg.Button('3',**bw), sg.Button("+",**bt)],    
    [sg.Button('0',**bw), sg.Button('.',**bw), sg.Button('=',**bo, bind_return_key=True)],
]

window = sg.Window('PyDataMath-II', layout=layout, background_color="#272533", return_keyboard_events=True)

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
        # If number is an integer, show without decimals
        if int(value) == value:
            formatted = f"{int(value):,}"
        else:
            # Otherwise show up to 4 decimals, but strip unnecessary trailing zeros
            formatted = f"{value:,.4f}".rstrip('0').rstrip('.')
        
        # Truncate if longer than max display length
        if len(formatted) > MAX_DISPLAY_LENGTH:
            formatted = formatted[:MAX_DISPLAY_LENGTH]
        
        window['_DISPLAY_'].update(formatted)
    except:
        # fallback for errors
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

# ===== Button/Key actions =====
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
    # enforce limits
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
            # enforce min/max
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
    event, values = window.read()
    if event is None or (isinstance(event, str) and event.lower() == 'q'):
        break

    if isinstance(event, str) and event in '0123456789':
        number_click(event)
    elif event in ['+','-','*','/']:
        operator_click(event)
    elif event in ['=','\r']:
        calculate_click()
    elif event in ['C','CE','Escape:27'] or (isinstance(event, str) and event.lower() == 'c'):
        clear_click()
        update_display(0.0)
        var['x_val'] = 0.0
        var['operator'] = ''
    elif event in ['BackSpace','\x08']:
        delete_last_digit()
    elif event == '.':
        if not var['decimal']:
            var['decimal'] = True

            # ensure there is something before the decimal
            if not var['front']:
                var['front'] = ['0']

            # show decimal immediately
            display = ''.join(var['front']) + '.'
            window['_DISPLAY_'].update(display)
    elif event == '%':
        percent_click()