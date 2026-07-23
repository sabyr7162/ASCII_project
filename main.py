import sys 
from colorama import Fore, Style, init
init()

def check_arguments():
    result_dict = {}
    # stupid approach. write loop 
    length = len(sys.argv)
    for i in range(1, length):
        if "--option" in sys.argv[i]:
            # banner = sys.argv[i].replace('--option==', '') # output file 
            result_dict['banner'] = sys.argv[i].split('=', 1)[1]
        elif '--color' in sys.argv[i]: # --color = <color> <letters to color> if letters not provided then color every letter


            # color = sys.argv[i].replace('--color==', '')
            result_dict['color'] = sys.argv[i].split('=', 1)[1] 
        elif '--align' in sys.argv[i]:
            align = sys.argv[i].replace('--align==', '')
            if align not in {'center', 'right', 'left', 'justify'}:
                raise ValueError(f'No such alignment option as {align}')
            else:
                result_dict['align'] = align
        elif '--reverse' in sys.argv[i]:
            # reverse_file = sys.argv[i].replace('--reverse==', '')
            result_dict['reverse_file'] = sys.argv[i].split('=', 1)[1]
        elif sys.argv[i] in {'standard.txt', 'shadow.txt', 'thinkertoy.txt'}:
            result_dict['template'] = sys.argv[i]
        else:
            result_dict['string'] = sys.argv[i]

    return result_dict
    

def main(): 
    config = check_arguments()

    if 'banner' in config:
        banner = config['banner']
    if 'color' in config:
        color = config['color']
    if 'align' in config:
        align = config['align']
    if 'reverse_file' in config:
        reverse_file = config['reverse_file']
    if 'template' in config:
        template = config['template']
    else:
        template = 'standard.txt'
    if 'string' in config:
        word = config['string']
    

    with open(template, 'r') as file:
        lines = file.readlines()

    words = word.split('\\n')
    for word in words:
        scheme = ['' for _ in range(8)]
        for idx in range(len(word)):
            start_index = (ord(word[idx]) - 32) * 9 + 1

            # if word[idx] == '/' and word[idx + 1] == 'n':
                
            
            for i in range(start_index, start_index + 8):
                # print([lines[i].rstrip('\r\n')])
                line_num = i - start_index
                scheme[line_num] += lines[i].rstrip('\r\n')

        with open(banner, 'w') as file:
            for i in scheme:
                print(i)
                file.write(i + '\n')


if __name__ == '__main__':
    main()