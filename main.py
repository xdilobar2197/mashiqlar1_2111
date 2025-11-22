# mashiqlar1_2111
# 1 - masala
def kassa(pul, tolov):

    if pul < 0 or tolov < 0:

        print('Xato manfiy qiymat kiritildi !')

    elif pul > tolov:

        print(f'Qaytim: {pul - tolov}')

    elif pul == tolov:
        print('Pul yetarli.')

    else:
        print('Pul yetmaydi.')


kassa(100, -2)
