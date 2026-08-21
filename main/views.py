import requests
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView

from .models import (
    MenyuBandi, AsosiyEkran, TajribaVaStatistika, Xizmat, 
    NegaBizniTanlashadi, OsishgaYordam, MijozFikri, 
    IjtimoiyTarmoq, FooterUstuni, KursYonalishi, KursArizasi
)
from .serializers import (
    MenyuBandiSerializer, AsosiyEkranSerializer, TajribaVaStatistikaSerializer, 
    XizmatSerializer, NegaBizniTanlashadiSerializer, OsishgaYordamSerializer, 
    MijozFikriSerializer, IjtimoiyTarmoqSerializer, FooterUstuniSerializer, 
    KursYonalishiSerializer, KursArizasiSerializer
)


class LandingPageAPIView(APIView):
    def get(self, request):
        data = {
            "nav_items": MenyuBandiSerializer(MenyuBandi.objects.all(), many=True).data,
            "hero_section": AsosiyEkranSerializer(AsosiyEkran.objects.first()).data if AsosiyEkran.objects.exists() else None,
            "experience_stats": TajribaVaStatistikaSerializer(TajribaVaStatistika.objects.first()).data if TajribaVaStatistika.objects.exists() else None,
            "services": XizmatSerializer(Xizmat.objects.all(), many=True).data,
            "why_choose_us": NegaBizniTanlashadiSerializer(NegaBizniTanlashadi.objects.first()).data if NegaBizniTanlashadi.objects.exists() else None,
            "growth_help": OsishgaYordamSerializer(OsishgaYordam.objects.first()).data if OsishgaYordam.objects.exists() else None,
            "testimonials": MijozFikriSerializer(MijozFikri.objects.all(), many=True).data,
            "social_medias": IjtimoiyTarmoqSerializer(IjtimoiyTarmoq.objects.all(), many=True).data,
            "footer_columns": FooterUstuniSerializer(FooterUstuni.objects.all(), many=True).data,
            "course_directions": KursYonalishiSerializer(KursYonalishi.objects.all(), many=True).data,
        }
        return Response(data, status=status.HTTP_200_OK)


def send_to_telegram(data):
    # Token va Chat ID to'g'ridan-to'g'ri yozildi
    BOT_TOKEN = "8861743274:AAELUhx4EsKTejDhpVWEwoOc9J8zi78sIMI"
    CHAT_ID = "8014422343"
    
    message = (
        f"🚀 Yangi ariza keldi!\n\n"
        f"👤 Ism: {data.get('full_name')}\n"
        f"📞 Tel: {data.get('phone_number')}\n"
        f"🎯 Yo'nalish: {data.get('direction_name')}"
    )
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Telegramga yuborishda xatolik: {e}")


class CourseApplicationCreateAPIView(CreateAPIView):
    queryset = KursArizasi.objects.all()
    serializer_class = KursArizasiSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        instance = serializer.save()
        
        direction_name = instance.direction.name if instance.direction else ""
        telegram_data = {
            'full_name': instance.full_name,
            'phone_number': instance.phone_number,
            'direction_name': direction_name
        }
        send_to_telegram(telegram_data)
        
        import urllib.parse
        text = f"Salom, mening ismim {instance.full_name}. Tel: {instance.phone_number}. Yo'nalish: {direction_name}"
        encoded_text = urllib.parse.quote(text)
        my_telegram_username = "SizningUsername" # O'zingizning Telegram username'ingizni yozasiz
        telegram_direct_url = f"https://t.me/{my_telegram_username}?text={encoded_text}"
        
        return Response(
            {
                "success": True,
                "message": "Arizangiz muvaffaqiyatli yuborildi!",
                "telegram_url": telegram_direct_url,
                "data": serializer.data
            },
            status=status.HTTP_201_CREATED
        )