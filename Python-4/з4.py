score_for_credit_history = {
    'отличная': 3,
    'хорошая': 1,
    'плохая': -2,
}

client = {}

age = int(input("Введите свой возраст: "))
if not (21 <= age <= 65):
    print("В выдаче кредита ОТКАЗАНО!")
    print("ПРИЧИНА: диапазон возраста для выдачи кредита от 21 до 65!")
else:
    every_month_income = int(input("Введите свой ежемесячный доход: "))
    if every_month_income < 15000:
        print("В выдаче кредита ОТКАЗАНО!")
        print("ПРИЧИНА: доход должен быть не менее 15,000 руб!")
    else:
        credit_history = input("Введите свою кредитную историю(отличная/хорошая/плохая): ")
        if credit_history not in ('отличная', 'хорошая', 'плохая'):
            print("В выдаче кредита ОТКАЗАНО!")
            print("ПРИЧИНА: значение кредитной истории не может принимать значение {}!".format(credit_history))
        else:
            is_has_credit = input("Есть ли у вас текущие кредиты?(y - если есть, иначе нет)\n") == 'y'
            credit_amount = int(input("Сумма запрашиваемого кредита: "))
            if credit_amount <= 0:
                print("В выдаче кредита ОТКАЗАНО!")
                print("ПРИЧИНА: сумма запрашиваемого кредита должна быть больше 0!")
            elif credit_amount > 5 * 12 * every_month_income:
                print("В выдаче кредита ОТКАЗАНО!")
                print("ПРИЧИНА: сумма кредита не должна превышать 5 годовых доходов!")
            else:
                credit_term = int(input("Срок кредита: "))
                if credit_term > 30:
                    print("В выдаче кредита ОТКАЗАНО!")
                    print("ПРИЧИНА: оформить кредит можно только на срок не более 30 лет!")
                elif age > 55 and credit_term > 10:
                    print("В выдаче кредита ОТКАЗАНО!")
                    print("ПРИЧИНА: при возрасте более 55 лет срок кредита ограничен 10 годами!")
                else:
                    is_has_deposit = input("Есть залог?(y/n)\n") == 'y'
                    if not is_has_deposit and credit_history == 'плохая':
                        print("В выдаче кредита ОТКАЗАНО!")
                        print("ПРИЧИНА: клиентам с плохой кредитной историей требуется залог!")
                    else:
                        score = 0
                        score += score_for_credit_history[credit_history]

                        if 30001 <= every_month_income <= 60000:
                            score += 1
                        elif 60001 <= every_month_income <= 100000:
                            score += 2
                        elif every_month_income > 100000:
                            score += 3

                        if 21 <= age <= 30:
                            score += 1
                        elif 31 <= age <= 50:
                            score += 2
                        elif 51 <= age <= 65:
                            score += 1

                        if not is_has_credit:
                            score += 2

                        if is_has_deposit:
                            score += 3

                        if credit_amount < every_month_income * 6:
                            score += 2

                        if score >= 8:
                            
                            print("Выдача кредита ОДОБРЕНА!")
                        elif 5 <= score <= 7:
                            print("Запрос на выдачу кредита НА РАССМОТРЕНИИ!")
                            print("ПРИЧИНА: кредитный балл {}!".format(score))
                        else:
                            print("В выдаче кредита ОТКАЗАНО!")
                            print("ПРИЧИНА: слишком низкий кредитный балл {}!".format(score))