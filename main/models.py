from django.db import models


class MenyuBandi(models.Model):
    title = models.CharField(max_length=50, verbose_name="Menyu nomi")
    url = models.CharField(max_length=255, verbose_name="Havola (URL)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Menyu bandi"
        verbose_name_plural = "Menyu bandlari"

    def __str__(self):
        return self.title


class AsosiyEkran(models.Model):
    title = models.CharField(max_length=255, verbose_name="Asosiy sarlavha")
    description = models.TextField(verbose_name="Tavsif matni")
    primary_btn_text = models.CharField(max_length=50, verbose_name="Asosiy tugma matni")
    secondary_btn_text = models.CharField(max_length=50, verbose_name="Ikkinchi tugma matni")
    hero_image = models.ImageField(upload_to='hero/', verbose_name="Asosiy rasm")

    class Meta:
        verbose_name = "Asosiy ekran"
        verbose_name_plural = "Asosiy ekran"

    def __str__(self):
        return "Asosiy ekran bloki"


class TajribaVaStatistika(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    button_text = models.CharField(max_length=50, verbose_name="Tugma matni")
    image = models.ImageField(upload_to='experience/', verbose_name="Rasm")
    
    stat_1_number = models.CharField(max_length=50, default="99+", verbose_name="1-statistika raqami")
    stat_1_text = models.CharField(max_length=100, default="Successful projects", verbose_name="1-statistika matni")
    stat_2_number = models.CharField(max_length=50, default="85%", verbose_name="2-statistika raqami")
    stat_2_text = models.CharField(max_length=100, default="Satisfied clients", verbose_name="2-statistika matni")
    stat_3_number = models.CharField(max_length=50, default="4.9 / 5.0", verbose_name="3-statistika raqami")
    stat_3_text = models.CharField(max_length=100, default="Average rating", verbose_name="3-statistika matni")

    class Meta:
        verbose_name = "Tajriba va statistika"
        verbose_name_plural = "Tajriba va statistika"

    def __str__(self):
        return "Tajriba va statistika bloki"


class Xizmat(models.Model):
    title = models.CharField(max_length=100, verbose_name="Xizmat nomi")
    description = models.TextField(verbose_name="Xizmat haqida qisqacha")
    image = models.ImageField(upload_to='services/', verbose_name="Xizmat rasmi")
    link_url = models.CharField(max_length=255, verbose_name="Batafsil havola (URL)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"

    def __str__(self):
        return self.title


class NegaBizniTanlashadi(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    image = models.ImageField(upload_to='why_us/', verbose_name="Rasm")

    class Meta:
        verbose_name = "Nega bizni tanlashadi"
        verbose_name_plural = "Nega bizni tanlashadi"

    def __str__(self):
        return "Nega bizni tanlashadi bloki"


class AfzallikBandi(models.Model):
    text = models.CharField(max_length=150, verbose_name="Afzallik bandi matni")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Afzallik bandi"
        verbose_name_plural = "Afzallik bandlari"

    def __str__(self):
        return self.text


class OsishgaYordam(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    background_image = models.ImageField(upload_to='growth/', verbose_name="Fon rasmi")
    video_url = models.CharField(max_length=255, verbose_name="Video havolasi")

    class Meta:
        verbose_name = "O'sishga yordam bloki"
        verbose_name_plural = "O'sishga yordam bloki"

    def __str__(self):
        return "O'sishga yordam bloki"


class MijozFikri(models.Model):
    client_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    client_role = models.CharField(max_length=100, verbose_name="Kasbi / Kompaniyasi")
    feedback = models.TextField(verbose_name="Fikr matni")
    client_avatar = models.ImageField(upload_to='testimonials/', verbose_name="Mijoz rasmi")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Mijoz fikri"
        verbose_name_plural = "Mijozlarning fikrlari"

    def __str__(self):
        return self.client_name


class IjtimoiyTarmoq(models.Model):
    name = models.CharField(max_length=50, verbose_name="Tarmoq nomi (Twitter, Instagram...)")
    icon_class = models.CharField(max_length=50, blank=True, null=True, verbose_name="Icon klassi")
    profile_url = models.URLField(verbose_name="Profil havolasi (URL)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Ijtimoiy tarmoq"
        verbose_name_plural = "Ijtimoiy tarmoqlar"

    def __str__(self):
        return self.name


class FooterUstuni(models.Model):
    title = models.CharField(max_length=50, verbose_name="Ustun nomi")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Footer ustuni"
        verbose_name_plural = "Footer ustunlari"

    def __str__(self):
        return self.title


class FooterHavolasi(models.Model):
    column = models.ForeignKey(FooterUstuni, on_delete=models.CASCADE, related_name='links', verbose_name="Qaysi ustunga tegishli")
    title = models.CharField(max_length=50, verbose_name="Havola nomi")
    url = models.CharField(max_length=255, verbose_name="Havola (URL)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartibi")

    class Meta:
        verbose_name = "Footer havolasi"
        verbose_name_plural = "Footer havolalari"

    def __str__(self):
        return self.title


class KursYonalishi(models.Model):
    name = models.CharField(max_length=100, verbose_name="Yo'nalish nomi")

    class Meta:
        verbose_name = "Kurs yo'nalishi"
        verbose_name_plural = "Kurs yo'nalishlari"

    def __str__(self):
        return self.name


class KursArizasi(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="Ism va Familiya")
    phone_number = models.CharField(max_length=20, verbose_name="Telefon raqam")
    direction = models.ForeignKey(KursYonalishi, on_delete=models.CASCADE, verbose_name="Tanlangan yo'nalish")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yuborilgan vaqt")

    class Meta:
        verbose_name = "Ariza"
        verbose_name_plural = "Arizalar"

    def __str__(self):
        return f"{self.full_name} - {self.direction.name}"