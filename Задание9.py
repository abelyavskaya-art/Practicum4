answer1 = str(input('Собака короткошёрстной породы?'))
if answer1 == 'да':
    answer2 = input('Рост собаки менее 50 см?')
    if answer2 == "да":
        answer3 = input('У собаки короткий хвост?')
        if answer3 == "нет":
            answer4 = input('У собаки длинные уши?')
            if answer4 == "нет":
                answer5 = input('У собаки короткое тело?')
                if answer5 == 'да':
                    print('мопс')
                else:
                    print('чихуахуа')
            else:
                print('гончая')
        else:
            print('английский бульдог')
    else:
        answer3 = input('Собака весит более 50 кг?')
        if answer3 == 'да':
            print('датский дог')
        else:
            print("фокс хаунд")
else:
    answer2 = input('Рост собаки менее 50?')
    if answer2 == 'да':
        answer3 = input('Усобаки доброжелательный характер?')
        if answer3 == 'да':
            print('кокер-спаниель')
        else:
            print('ирландский сеттер')
    else:
        answer3 = input('У собаки рост менее 70 см?')
        if answer3 == "нет":
            answer4 = input('Окрас рыжий с белыми отметинами?')
            if answer4 == 'нет':
                answer5 = input('Белоснежный окрас?')
                if answer5 == 'да':
                    print("ирландский волкодав")
                else:
                    print('ньюфаундленд')
            else:
                print('сербернар')
        else:
            answer4 = input('У собаки длинные уши?')
            if answer4 == 'да':
                print('большой вандейский грифон')
            else:
                print('колли')
