# Mock ID Generators

In order to run these scripts from the terminal, you'll need to clone the repository or download the files. You'll also need to make sure that you have Python 3 installed. To check which version of python you have installed, type in `python --version` or `python3 --version` into the terminal. If you don't have Python 3 installed, install Python 3 using Homebrew or from [https://www.python.org/downloads](www.python.org/downloads). 

You can execute the scripts by providing the filename and the number of identifiers desired:

```bash
python3 PROGRAM_NAME.py SOME_FILE_NAME.csv NUMBER_OF_IDENTIFIERS
```

For example, if you want to generate 1000 fake maids, you'll run the following command `python3 maid-generator.py test-file.csv 1000`. The output of this command will be a CSV containing 1000 uuids (fake maids) in a single column.

Another example, if you want to generate 10,000 IP address, you can use the following command `python3 ip-generator.py test-file.csv 10000`. The output of this command will be a CSV containing 10,000 IP Addresses in a single column.

