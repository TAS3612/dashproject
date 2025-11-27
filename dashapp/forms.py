from django.forms import ModelForm
from .models import Reservation


class ReservationForm(ModelForm):
    class Meta:
        model = Reservation
        fields = '__all__'


from django.contrib.auth.forms import UserCreationForm
# models.pyで定義したカスタムUserモデルをインポート
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    """UserCreationFormのサブクラス"""

    class Meta:
        """UserCreationFormのインナークラス

        Attributes:
          model: 連携するUserモデル
          fields: フォームで使用するフィールド
        """

        # 連携するUserモデルを設定
        model = CustomUser
        # フォームで使用するフィールドを設定
        # ユーザー名、パスワード、パスワード(確認用) ※メールアドレスは不要
        fields = ("username", "password1", "password2")