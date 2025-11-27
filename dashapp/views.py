from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.views.generic import CreateView
from django.views.generic.edit import FormMixin
from django.views.generic.edit import DeleteView
from django.contrib import messages
from django.core.serializers import serialize
from django.utils import timezone
import json
from .models import *
from .forms import *

from django.views.generic.base import TemplateView
# Create your views here.
class IndexView(TemplateView):
    template_name = 'index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # データベースから予約情報を取得してJSON形式で渡す
        reservations = Reservation.objects.all().order_by('start_time')
        reservations_data = []
        for reservation in reservations:
            # タイムゾーンをAsia/Tokyoに変換（既にtimezone-awareな場合はそのまま）
            start_time = reservation.start_time
            end_time = reservation.end_time
            if timezone.is_aware(start_time):
                # 既にtimezone-awareな場合はそのまま使用
                start_iso = start_time.isoformat()
                end_iso = end_time.isoformat()
            else:
                # timezone-naiveな場合はAsia/Tokyoとして扱う
                start_iso = start_time.isoformat()
                end_iso = end_time.isoformat()
            
            reservations_data.append({
                'id': reservation.id,
                'title': reservation.title,
                'start': start_iso,
                'end': end_iso,
                'room': reservation.room.name if reservation.room else '',
                'user': reservation.user.username if reservation.user else '',
            })
        context['reservations_json'] = json.dumps(reservations_data)
        return context
    # reports/views.py
class InformView(TemplateView, FormMixin):
    template_name = 'inform.html'
    form_class = ReservationForm
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.method == 'POST':
            context['form'] = ReservationForm(self.request.POST)
        else:
            context['form'] = ReservationForm()
        
        # データベースから予約情報を取得してJSON形式で渡す
        reservations = Reservation.objects.all().order_by('start_time')
        reservations_data = []
        for reservation in reservations:
            start_time = reservation.start_time
            end_time = reservation.end_time
            if timezone.is_aware(start_time):
                start_iso = start_time.isoformat()
                end_iso = end_time.isoformat()
            else:
                # timezone-naiveな場合はAsia/Tokyoとして扱う
                start_iso = start_time.isoformat()
                end_iso = end_time.isoformat()
            
            reservations_data.append({
                'id': reservation.id,
                'title': reservation.title,
                'start': start_iso,
                'end': end_iso,
                'room': reservation.room.name if reservation.room else '',
                'user': reservation.user.username if reservation.user else '',
            })
        context['reservations_json'] = json.dumps(reservations_data)
        return context
    
    def post(self, *args, **kwargs):
        # Roomオブジェクトの存在確認
        try:
            room = Room.objects.get(pk=1)
        except Room.DoesNotExist:
            messages.error(self.request, 'エラー: Room(id=1)が存在しません。管理画面でRoomを作成してください。')
            return redirect('dashapp:inform')
        
        form = ReservationForm(self.request.POST)
        if form.is_valid():
            try:
                reservation = form.save()
                messages.success(self.request, f'予約「{reservation.title}」が正常に保存されました。')
                return redirect('dashapp:inform')
            except Exception as e:
                messages.error(self.request, f'保存中にエラーが発生しました: {str(e)}')
                return self.form_invalid(form)
        else:
            # フォームのエラーを表示
            error_messages = []
            for field, errors in form.errors.items():
                for error in errors:
                    error_messages.append(f'{field}: {error}')
            messages.error(self.request, f'フォームのバリデーションエラー: {", ".join(error_messages)}')
            return self.form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('dashapp:inform')

class SignUpView(CreateView):
    # forms.pyで定義したフォームのクラス
    form_class = CustomUserCreationForm
    # レンダリングするテンプレート
    template_name = "signup.html"
    # サインアップ完了後のリダイレクト先のURLパターン
    success_url = reverse_lazy('dashapp:signup_success')

    def form_valid(self, form):
        # formオブジェクトのフィールドの値をデータベースに保存
        user = form.save()
        self.object = user
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)

class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"