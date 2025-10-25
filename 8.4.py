cm = 164
inches_total = round(cm / 2.54)
feet = inches_total // 12
inches_remainder = inches_total % 12


print(f'I am {cm}cm tall, i.e. {feet} feet and {inches_remainder} inches')