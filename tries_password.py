tries = 4
mainpassword = 'abdalqader'
inputpassword = input('Write Your Pssword : ')

while inputpassword != mainpassword:

    tries -= 1

    print(f'Wrong Password{'last' if tries == 0 else tries} Chance Left')

    inputpassword = input('Write Your Password : ')

    if tries == 0 :
        print(f'All Tries Is Finished!!!')

        break

        print(f' Will Not Print')

else:
        print(f'Correct Password')
