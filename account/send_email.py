from django.core.mail import send_mail

from decouple import config


HOST = config('HOST_FOR_SEND_EMAIL')

def send_activation_code(email, activation_code):
    activation_url = f'{HOST}/account/activate/?u={activation_code}'
    send_mail (
        subject='Активация аккаунта.',
        message=f'Для активации аккаунта перейдите по этой ссылке: {activation_url}',
        from_email = 'abdrakhman0v.006@gmail.com',
        recipient_list = [email]
    )