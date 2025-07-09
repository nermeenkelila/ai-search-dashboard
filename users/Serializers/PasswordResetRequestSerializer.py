from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import HttpResponse
from users.Repositories.IUserRepository import IUserRepository
from injector import inject
from django.core.mail import EmailMultiAlternatives


class PasswordResetRequestSerializer(serializers.Serializer):

    email = serializers.EmailField()

    @inject
    def __init__(self, *args,  repository: IUserRepository, **kwargs):
        super().__init__(*args, **kwargs)
        self.repository = repository
    
    def validate_email(self, value):
        if not self.repository.filter(email=value).exists():
            raise serializers.ValidationError("User with this email does not exist.")
        return value
    
    def save(self):
        email = self.validated_data['email']
        user = self.repository.getByEmail(email=email)
        refresh = RefreshToken.for_user(user)
        reset_token = str(refresh.access_token)
        print(email)
        print(f"{settings.FRONTEND_LINK}reset-password?token={reset_token}")
        
        # Send email with reset token
        subject = 'Password Reset Request'
        text_content = f"""
        Please use this token to reset your password: {reset_token}
        """
        
        html_content = f"""
        <html>
        <body>
            <h2>Password Reset</h2>
            <p>Hello {user.full_name},</p>
            <p>You requested a password reset. Use this token:</p>
            <p><strong>{reset_token}</strong></p>
            <p>Or <a href="{settings.FRONTEND_LINK}auth/reset-password?token={reset_token}">click here</a> to reset your password.</p>
            <p>If you didn't request this, please ignore this email.</p>
        </body>
        </html>
        """
        
        try:
            msg = EmailMultiAlternatives(
            subject,
            text_content,
            settings.DEFAULT_FROM_EMAIL,
            [email]
        )
            msg.attach_alternative(html_content, "text/html")
            msg.send()
        except Exception as e:
            return HttpResponse(f"Failed to send email: {str(e)}")
        return user