from rest_framework import serializers
from .models import (
    MenyuBandi, AsosiyEkran, TajribaVaStatistika, Xizmat, 
    NegaBizniTanlashadi, AfzallikBandi, OsishgaYordam, 
    MijozFikri, IjtimoiyTarmoq, FooterUstuni, 
    FooterHavolasi, KursYonalishi, KursArizasi
)

class MenyuBandiSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenyuBandi
        fields = ['id', 'title', 'url', 'order']

class AsosiyEkranSerializer(serializers.ModelSerializer):
    class Meta:
        model = AsosiyEkran
        fields = ['id', 'title', 'description', 'primary_btn_text', 'secondary_btn_text', 'hero_image']

class TajribaVaStatistikaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TajribaVaStatistika
        fields = '__all__'

class XizmatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Xizmat
        fields = ['id', 'title', 'description', 'image', 'link_url', 'order']

class AfzallikBandiSerializer(serializers.ModelSerializer):
    class Meta:
        model = AfzallikBandi
        fields = ['id', 'text', 'order']

class NegaBizniTanlashadiSerializer(serializers.ModelSerializer):
    class Meta:
        model = NegaBizniTanlashadi
        fields = ['id', 'title', 'description', 'image']

class OsishgaYordamSerializer(serializers.ModelSerializer):
    class Meta:
        model = OsishgaYordam
        fields = '__all__'

class MijozFikriSerializer(serializers.ModelSerializer):
    class Meta:
        model = MijozFikri
        fields = ['id', 'client_name', 'client_role', 'feedback', 'client_avatar', 'order']

class IjtimoiyTarmoqSerializer(serializers.ModelSerializer):
    class Meta:
        model = IjtimoiyTarmoq
        fields = ['id', 'name', 'icon_class', 'profile_url', 'order']

class FooterHavolasiSerializer(serializers.ModelSerializer):
    class Meta:
        model = FooterHavolasi
        fields = ['id', 'title', 'url', 'order']

class FooterUstuniSerializer(serializers.ModelSerializer):
    links = FooterHavolasiSerializer(many=True, read_only=True)
    class Meta:
        model = FooterUstuni
        fields = ['id', 'title', 'order', 'links']

class KursYonalishiSerializer(serializers.ModelSerializer):
    class Meta:
        model = KursYonalishi
        fields = ['id', 'name']

class KursArizasiSerializer(serializers.ModelSerializer):
    class Meta:
        model = KursArizasi
        fields = ['id', 'full_name', 'phone_number', 'direction', 'created_at']
        read_only_fields = ['created_at']