import inflect
p = inflect.engine()

def main():
    who = []
    count = 0
    while True:
        try:
            who += [input("Name: ")]
            count += 1
        except EOFError:
            print("Adieu, Adieu, to")
            break







main()








##print('there', p.plural_verb('was', count), p.number_to_words(count), p.plural_noun('person', count), 'by the door')


