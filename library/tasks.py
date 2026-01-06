from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from library.utils import custom_date_util


@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass


@shared_task
def check_overdue_loans():
    current_date = custom_date_util()
    due_loans = Loan.objects.filter(due_date__lt=current_date, is_returned=False)
    for loan in due_loans:
        try:
            print(f"sending loan notification for loan {loan.id}")
            send_loan_notification(loan.id)
            print(f"loan notification for loan {loan.id} sent")
        except Exception as e:
            print(e)
    # we can add other loggers too
