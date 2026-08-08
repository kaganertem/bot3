import os
import random
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()  # .env dosyasındaki DISCORD_TOKEN değişkenini yükler
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ---------------------------------------------------------------------
# İçerik verileri
# ---------------------------------------------------------------------

GERCEKLER = [
    (
        "Sanayi Devrimi'nden bu yana küresel ortalama sıcaklık yaklaşık "
        "1,1-1,2°C arttı."
    ),
    (
        "Atmosferdeki CO2 seviyesi 420 ppm'i aştı; bu, son 800.000 yılın "
        "en yüksek seviyesidir."
    ),
    (
        "Dünya genelindeki buzullar 1990'lardan bu yana hızlanan bir "
        "şekilde erimeye devam ediyor."
    ),
    (
        "Okyanuslar, insan kaynaklı ısının %90'ından fazlasını emiyor ve "
        "bu da deniz canlılarını etkiliyor."
    ),
    (
        "Okyanuslar fazladan CO2 emdikçe asitleşiyor, bu da mercan "
        "resiflerine ve deniz yaşamına zarar veriyor."
    ),
    (
        "Son 50 yılda aşırı hava olaylarının (sel, kuraklık, orman "
        "yangını) sıklığı belirgin şekilde arttı."
    ),
    (
        "Küresel deniz seviyesi 20. yüzyıl başından bu yana yaklaşık 20 "
        "cm yükseldi."
    ),
    (
        "Enerji, tarım, ulaşım ve sanayi sektörleri küresel sera gazı "
        "emisyonlarının büyük çoğunluğunu oluşturuyor."
    ),
    (
        "Permafrost (donmuş toprak) erimesi, içinde hapsolmuş metan "
        "gazının atmosfere karışmasına yol açabilir."
    ),
    (
        "2015 Paris Anlaşması'nın hedefi, küresel ısınmayı sanayi öncesi "
        "döneme göre 1,5°C ile sınırlamak."
    ),
]

IPUCLARI = [
    (
        "Mümkün olduğunda toplu taşıma, bisiklet veya yürüyüşü tercih et; "
        "araç kullanımını azalt."
    ),
    (
        "Evde LED ampuller kullan ve kullanılmayan cihazları fişten çek; "
        "enerji tüketimini azalt."
    ),
    (
        "Et ve süt ürünleri tüketimini azaltmak, karbon ayak izini önemli "
        "ölçüde düşürebilir."
    ),
    (
        "Yerel ve mevsimsel ürünler satın al; uzun mesafeli taşımacılığın "
        "karbon maliyetinden kaçın."
    ),
    "Geri dönüşüm yap ve tek kullanımlık plastik ürünlerden kaçın.",
    (
        "Evinizin yalıtımını iyileştirmek, ısıtma/soğutma için harcanan "
        "enerjiyi azaltır."
    ),
    "Mümkünse yenilenebilir enerji tedarikçilerine geçmeyi değerlendir.",
    (
        "İhtiyacın olmayan eşyaları tamir et veya ikinci el al; gereksiz "
        "üretim/tüketimi azalt."
    ),
    "Su tüketimini azalt; su arıtma ve pompalama da enerji gerektirir.",
    (
        "Çevrenle iklim değişikliği hakkında konuş; farkındalık, kolektif "
        "eylemin ilk adımıdır."
    ),
]

ISTATISTIKLER = {
    "sicaklik": (
        "Küresel ortalama sıcaklık, 1850-1900 dönemine göre yaklaşık "
        "1,1-1,2°C arttı (IPCC, 2023)."
    ),
    "co2": (
        "Atmosferdeki CO2 konsantrasyonu 2024 itibarıyla yaklaşık 420 ppm "
        "seviyesinde."
    ),
    "deniz": (
        "1900'den bu yana küresel ortalama deniz seviyesi yaklaşık 21-24 "
        "cm yükseldi."
    ),
    "buz": (
        "Arktik deniz buzu, 1979-2023 arasında on yılda ortalama %13 "
        "oranında azaldı."
    ),
    "emisyon": (
        "Enerji sektörü, küresel sera gazı emisyonlarının yaklaşık %73'ünden "
        "sorumlu."
    ),
}

KAYNAKLAR = [
    ("IPCC (Hükümetlerarası İklim Değişikliği Paneli)", "https://www.ipcc.ch"),
    ("NASA - Climate Change", "https://climate.nasa.gov"),
    ("NOAA - Climate.gov", "https://www.climate.gov"),
    ("BM İklim Değişikliği (UNFCCC)", "https://unfccc.int"),
    (
        "Our World in Data - CO2 ve İklim",
        "https://ourworldindata.org/co2-and-greenhouse-gas-emissions",
    ),
]


# ---------------------------------------------------------------------
# Olaylar
# ---------------------------------------------------------------------

@bot.event
async def on_ready():
    print(f"Giriş yapıldı: {bot.user}")
    await bot.change_presence(
        activity=discord.Game(name="!yardım | İklim Botu")
    )


# ---------------------------------------------------------------------
# Komutlar
# ---------------------------------------------------------------------

@bot.command(name="yardim", aliases=["help"])
async def yardim(ctx):
    embed = discord.Embed(
        title="🌍 İklim Değişikliği Botu - Komutlar",
        description=(
            "Aşağıdaki komutları kullanarak iklim değişikliği hakkında "
            "bilgi alabilirsin:"
        ),
        color=discord.Color.green(),
    )
    embed.add_field(
        name="!iklim",
        value="Rastgele bir iklim değişikliği gerçeği paylaşır.",
        inline=False,
    )
    embed.add_field(
        name="!ipucu",
        value="Sürdürülebilirlik için pratik bir ipucu verir.",
        inline=False,
    )
    embed.add_field(
        name="!istatistik <konu>",
        value=(
            "Belirli bir konuda istatistik gösterir. Konular: "
            "sicaklik, co2, deniz, buz, emisyon"
        ),
        inline=False,
    )
    embed.add_field(
        name="!kaynaklar",
        value="Güvenilir iklim bilgisi kaynaklarını listeler.",
        inline=False,
    )
    embed.add_field(
        name="!ayakizi",
        value="Karbon ayak izi hakkında kısa bir rehber gösterir.",
        inline=False,
    )
    embed.add_field(
        name="!kaynaklar",
        value="Güvenilir iklim bilgisi kaynaklarını listeler.",
        inline=False,
    )
    embed.add_field(
        name="!ayakizi",
        value="Karbon ayak izi hakkında kısa bir rehber gösterir.",
        inline=False,
    )
    await ctx.send(embed=embed)


@bot.command(name="iklim")
async def iklim(ctx):
    fact = random.choice(GERCEKLER)
    embed = discord.Embed(
        title="🌡️ İklim Gerçeği",
        description=fact,
        color=discord.Color.orange(),
    )
    await ctx.send(embed=embed)


@bot.command(name="ipucu")
async def ipucu(ctx):
    tip = random.choice(IPUCLARI)
    embed = discord.Embed(
        title="♻️ Sürdürülebilirlik İpucu",
        description=tip,
        color=discord.Color.blue(),
    )
    await ctx.send(embed=embed)


@bot.command(name="istatistik")
async def istatistik(ctx, konu: str = None):
    if konu is None or konu.lower() not in ISTATISTIKLER:
        konular = ", ".join(ISTATISTIKLER.keys())
        mesaj = (
            f"Lütfen geçerli bir konu belirt. "
            f"Kullanılabilir konular: **{konular}**\n"
            f"Örnek: `!istatistik sicaklik`"
        )
        await ctx.send(mesaj)
        return

    veri = ISTATISTIKLER[konu.lower()]
    embed = discord.Embed(
        title=f"📊 İstatistik: {konu.capitalize()}",
        description=veri,
        color=discord.Color.purple(),
    )
    await ctx.send(embed=embed)


@bot.command(name="kaynaklar")
async def kaynaklar(ctx):
    embed = discord.Embed(
        title="📚 Güvenilir İklim Bilgisi Kaynakları",
        color=discord.Color.teal(),
    )
    for isim, link in KAYNAKLAR:
        embed.add_field(name=isim, value=link, inline=False)
    await ctx.send(embed=embed)


@bot.command(name="ayakizi")
async def ayakizi(ctx):
    embed = discord.Embed(
        title="👣 Karbon Ayak İzi Nedir?",
        description=(
            "Karbon ayak izi, bir kişi, ürün veya faaliyetin doğrudan ve "
            "dolaylı olarak atmosfere saldığı sera gazı miktarının toplamıdır "
            "(CO2 eşdeğeri olarak ölçülür).\n\n"
            "Ayak izini azaltmak için ulaşım, enerji, beslenme ve tüketim "
            "alışkanlıklarını gözden geçirmek büyük fark yaratabilir. Daha "
            "fazla ipucu için `!ipucu` komutunu dene!"
        ),
        color=discord.Color.dark_green(),
    )
    await ctx.send(embed=embed)


# ---------------------------------------------------------------------
# Hata yönetimi
# ---------------------------------------------------------------------

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send(
            "Bu komutu tanımıyorum. Komut listesi için "
            "`!yardim` yaz."
        )
    else:
        print(f"Hata: {error}")


bot.run(TOKEN)
