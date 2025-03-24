import inflect
p = inflect.engine()

def main():
    who = []
    while True:
        try:
            who += [input("Name: ")]
        except EOFError:
            return False

print(who)



count = 0
main()








##print('there', p.plural_verb('was', count), p.number_to_words(count), p.plural_noun('person', count), 'by the door')


