import uuid
import sys

try:
    filename = sys.argv[1]
    num_of_identifiers = sys.argv[2]
except IndexError as ierror:
    print('Missing arguments.\nInclude the filename followed by the number of identifiers, e.g., python3 program.py somefilename.csv 1000')
else: 
    try:
        file = open(filename, 'w', encoding='utf-8')
    except OSError:
        print('Cannot open' + filename)
    else:
        try: 
            if int(num_of_identifiers) <= 0:
                raise ValueError("The number of identifiers provided in the arguments should be greater than 0.")
            for x in range(int(num_of_identifiers)):
                identifier = str(uuid.uuid4()).upper()
                try:
                    file.write('{}\n'.format(identifier))
                except OSError as oserr:
                    print(oserr + '\n' + 'Cannot write to ' + filename)
            try:
                file.close()
            except ValueError as verr:
                print(verr + '\n' + 'Cannot close an already closed file.')
        except ValueError as verr:
            print(verr)
