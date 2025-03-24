import inflect
p = inflect.engine()

def main():
    who = []
    count = 0
    while True:
        try:
            who += [input("Name: ")]
        except EOFError:
            print(f"Adieu, adieu, to {p.join((who))}")
            break







main()








##print('there', p.plural_verb('was', count), p.number_to_words(count), p.plural_noun('person', count), 'by the door')


