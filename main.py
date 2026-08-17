import sys 
import argparse
from colorama import Fore, Style, init
import shutil
init()

COLOR_MAP = {
    'red': Fore.RED,
    'green': Fore.GREEN,
    'yellow': Fore.YELLOW,
    'blue': Fore.BLUE,
    'magenta': Fore.MAGENTA,
    'cyan': Fore.CYAN,
    'white': Fore.WHITE
}

def check_arguments():
    parser = argparse.ArgumentParser(description='ASCII Art')
    parser.add_argument('string', default=None, help='Text to convert to ASCII art')
    parser.add_argument('--template', default='standard.txt', help='Template of ASCII art')
        
    parser.add_argument('--output', dest='banner',default=None, help='Output file to save ASCII art')
    parser.add_argument('--color', nargs='+', default=False, help='Color name or RGB hex/value')
    parser.add_argument('--align', choices=['center', 'left', 'right', 'justify'], help="Alignment for text")
    parser.add_argument('--reverse', dest='reverse_file', help='File with ASCII art to convert back')

    return vars(parser.parse_args())
    

def main(): 
    config = check_arguments()

    string = config.get('string')
    if not string:
        print('No string was provided')
        sys.exit(1) 
    template = config.get('template')
    # print(template)
    banner = config.get('banner')
    color = config.get('color')
    align = config.get('align')
    reverse = config.get('reverse_file')
    apply_all = False
    if color:
        length = len(color)
        color_code = COLOR_MAP.get(color[0].lower(), '')
        if length == 1:
            apply_all = True
        if length == 2:
            letters = color[1]

    
    if banner:
        open(banner, 'w').close()
        
    try:
        with open(template, 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f'ERROR: template {template} not found')
        sys.exit(1)

    words = string.split('\\n')
    overall_length = len(words)
    should_color = False
    for word in words:
        scheme = ['' for _ in range(8)]

        for idx in range(len(word)):
            start_index = (ord(word[idx]) - 32) * 9 + 1
            if color:
                should_color = apply_all or (word[idx] in letters)

            # if word[idx] == '/' and word[idx + 1] == 'n':
            for i in range(start_index, start_index + 8):
                #print([lines[i].rstrip('\r\n')])
                line_num = i - start_index
                char_line = lines[i].rstrip('\r\n')
                # scheme[line_num] += lines[i].rstrip('\r\n')
                if should_color:
                    scheme[line_num] += f'{color_code}{char_line}{Style.RESET_ALL}'
                else:
                    scheme[line_num] += char_line

        terminal_width = shutil.get_terminal_size().columns
        art_width = len(word) * 8 + 10
        spaces = terminal_width - art_width
        between_space = spaces // overall_length

        for i in scheme:
            if align: 
                match align: 
                    case 'right':
                        print(" " * spaces + i)
                    case 'left':
                        print(i + ' ' * spaces)
                    case 'center':
                        print(' ' * (spaces // 2) + i)
                    case 'justify':
                        print(i)
            else:
                print(i)
        print(' ' * between_space)

        if banner:
            with open(banner, 'a') as file:
                for i in scheme:
                    file.write(i + '\n')
                

if __name__ == '__main__':
    main()