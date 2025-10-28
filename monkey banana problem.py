def monkey_banana():
    room = {'box': False, 'monkey': 'floor', 'bananas': 'ceiling'}
    if room['monkey'] == 'floor':
        room['box'] = True
        room['monkey'] = 'box'
    if room['monkey'] == 'box' and room['bananas'] == 'ceiling':
        print('Monkey gets the bananas')

monkey_banana()
