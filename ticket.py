has_VIP=False
has_ticket=True
if has_ticket and has_VIP:
    print('you are on VIP admission')
else:
    print('you are on standard admission')

has_VIP=False
has_ticket=True
if has_ticket or has_VIP:
    print('you are on VIP admission')
else:
    print('you are on standard')