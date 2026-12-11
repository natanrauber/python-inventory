from common import *
from inventory import *
import json
from pathlib import Path

# resolve the data file relative to this script, not the working directory
DATA_FILE = Path(__file__).resolve().parent / 'data' / 'inventory.json'


def saveData():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as myFile:
        json.dump(inventory.toJson(), myFile, ensure_ascii=False, indent=4)


# read data
with open(DATA_FILE, 'r') as myFile:
    data = myFile.read()

inventory = Inventory(json.loads(data))
key = 9

while key != 0:
    # print menu
    clearConsole()
    print('[AVAILABLE OPERATIONS]\n')
    print('[1] - ADD')
    print('[2] - REMOVE')
    print('[3] - PRINT')
    print('[4] - SEARCH')
    print('[5] - RESUME VALUES')
    print('[0] - EXIT')

    # read input
    key = int(input('\n'))

    # input 1 - add items
    if key == 1:
        inventory.add()
        saveData()

    # input 2 - remove items
    if key == 2:
        clearConsole()
        print("[REMOVE]")
        inventory.remove()
        saveData()

    # input 3 - print items
    if key == 3:
        clearConsole()
        print("[PRINT]")
        inventory.printList()
        input('\nPress any key to proceed...')

    # input 4 - search items
    if key == 4:
        clearConsole()
        print("[SEARCH]")
        inventory.find()

    # input 5 - resume items value
    if key == 5:
        clearConsole()
        print("[RESUME VALUES]")
        inventory.resumeValue()

# save data
saveData()
