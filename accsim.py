accs = {
	'admin': 'admin',
	'newyork': 'passworrd'
}


def login():
	login = input('Ваш логин: ')
	passwd = input('Ваш пароль: ')
	if login in accs:
		if accs[login] == passwd:
			print('Вы успешно вошли!')
			return True
		else:
			print('Проверьте правильно ли вы ввели пароль или логин')
			return False

	else:
		print(f'Такого логина или пароля не существует, проверьте все ли правильно ввели')
		return False

login()
