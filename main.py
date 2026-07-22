import sys 

def check_arguments(command):
    # stupid approach. write loop 
    if len(command) == 4:
        if '--option' in sys.argv[1]:
            banner = sys.argv[1].replace('--option==', '')
            word = sys.argv[2]
            template = sys.argv[3]
            return banner, word, template
        else:
            word = sys.argv[1]
            return word
    



def main():
    with open('standard.txt', 'r') as file:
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