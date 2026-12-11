# Yapay zekâya kod yazdırıyorum. Ama kendi kodunu onaylamasına izin vermiyorum.

## Çalışan kod, güvenilir kod demek değil

Yapay zekâ ile uygulama geliştiriyorum. Ancak bir süredir önemli bir kuralım var: **Kod yazan yapay zekânın kendi kodunu tek başına onaylamasına izin vermiyorum.**

Vibe Coding sayesinde kısa sürede çalışan bir uygulama ortaya çıkarmak mümkün. Fakat çalışan bir uygulama ile doğru çalışan, güvenli ve sürdürülebilir bir uygulama arasında büyük bir fark var. Yapay zekâ kod yazabiliyor, test oluşturabiliyor, kendi testlerini çalıştırabiliyor ve sonunda her şeyin doğru çalıştığını söyleyebiliyor.

Peki ya testlerin kendisi yetersizse? Ya yapay zekâ en başta yanlış bir varsayım yaptıysa? Geliştirme sırasında oluşan bir yanlış varsayım, testlere ve son incelemeye de taşınabilir. Bu yüzden tek bir oturumun kendi çalışması hakkındaki değerlendirmesini yeterli görmüyorum.

### Independent AI Review Loop (IRL)

Kendi projelerimde kullandığım bu iş akışı, bağımsız inceleme, regresyon testi ve insan onayı gibi mevcut yazılım mühendisliği pratiklerini AI destekli geliştirmeye uyarlıyor. Yeni bir bilimsel yöntem veya güvenlik garantisi değil.

> **Geliştirici AI:** Kodu geliştirir, testleri yazar, bulguları değerlendirir ve doğrulanan problemleri düzeltir.

> **Denetçi AI:** Kaynak kodu ve gereksinimleri inceler; varsayımları sorgular, testleri doğrular ve kanıtlı bulgular üretir.

> **İnsan / Proje sahibi:** Kapsamı, yetkileri ve kabul kriterlerini belirler; kalan riskleri değerlendirir ve son kararı verir.

Aynı modelle farklı oturumlar kullanılabilir; mümkünse farklı model veya sağlayıcı da tercih edilebilir. Kritik nokta, bağlamın ve sorumlulukların ayrılmasıdır. Bu ayrım ortak kör noktaları tamamen ortadan kaldırmaz.

<!-- pagebreak -->

## Denetim döngüsü

Her aşama belirli bir kaynak sürümüne, kanıta ve yetki sınırına bağlıdır.

![Denetim döngüsü: hazırlık, denetim, düzeltme, doğrulama, insan kararı; açık bulgular düzeltmeye döner](../assets/review-loop-tr.svg)

*Şekil 1. Açık veya yeni bulgu varsa düzeltme ve doğrulama tekrarlanır.*

### Başlamadan önce

İncelenecek commit'i ve çalışma ağacını sabitleyin. Denetçiye ürün gereksinimlerini verin; geliştiricinin önceki yorumlarını doğrulanmış sonuçlar olarak sunmayın. Mümkünse temiz, izole ve salt okunur bir kopya kullanın. Testler için ayrı bir çalışma alanı ayırın.

Gizli anahtarları, üretim erişimini ve gerçek kullanıcı verilerini paylaşmayın. Denetçi orijinal kodu değiştirmesin; bulgular geliştiriciye dönsün. Her düzeltme için yeni kod sürümü ve bağımsız kapanış kanıtı kaydedilsin.

<!-- pagebreak -->

## Bütün testlerin geçmesi yeterli mi?

Hayır. Bir testin başarılı olması, o testin gerçekten anlamlı olduğunu kanıtlamaz. Benim sorduğum ikinci soru şu: **Bu testler hangi yanlış davranışları yakalayabiliyor?** Mutation testing, kodda kontrollü değişiklikler yaparak testlerin bunları yakalayıp yakalayamadığını ölçer.

| Beklenen koşul | Mutasyon |
| --- | --- |
| `age >= 18` | `age > 18` |
| 18 yaşındaki kullanıcı kabul edilir. | 18 yaşındaki kullanıcı reddedilir. |

> **Testin görevi:** 18 yaş için yazılan test mutasyonu yakalarsa test başarısız olur: mutasyon öldürülür. Testler hâlâ geçiyorsa mutasyon hayatta kalır; eksik sınır testi veya eşdeğerlik olasılığı araştırılır.

*Şekil 2. Kontrollü, örnek bir mutasyon. Gerçek proje bulgusu değildir.*

### Kendi uygulamamdan: Ally

Spor performansı uygulamam Ally'de temel altyapı ile performans motoru için bağımsız inceleme aşamaları kullandım. Geliştirme raporlarını tek başına yeterli görmeyip iş mantığını, güvenlik kurallarını, veri yönetimini ve testlerin doğrulama gücünü ayrı ayrı ele aldık. Mutasyon incelemeleri ve yeniden doğrulama bu yaklaşımın parçası oldu.

Mühendislik açısından bir aşamanın kabul edilmesi, bilimsel doğrulama veya ürünün yayın onayı anlamına gelmiyor. Bunları ayrı kararlar olarak tutuyoruz. Bu ayrım özellikle hassas veriler işleyen ve kullanıcıya performans önerileri sunan uygulamalarda önemli.

*Not: Bu yazıda orijinal denetim raporlarıyla karşılaştırılmamış sayısal sonuçlar ve tekil bulgular kullanılmamıştır.*

<!-- insert:prompts -->

## Hız kadar doğrulama da önemli

### Her projeye aynı denetim gerekli mi?

Hayır. Basit bir kişisel uygulamanın ihtiyaçlarıyla sağlık, finans veya kişisel veri işleyen bir ürünün ihtiyaçları aynı değil. Denetim kapsamını uygulamanın etkisine ve riskine göre belirleyin.

> **Quick Audit:** Küçük veya düşük riskli projeler için: temel iş mantığı, veri yönetimi, güvenlik, mevcut testler ve kritik bulguların yeniden doğrulanması.

> **Full Independent Audit:** Daha karmaşık veya yüksek riskli ürünler için: kapsamlı mimari ve güvenlik incelemesi, negatif ve sınır testleri, mutasyonlar, regresyon, veri yönetişimi ve ayrı yayın kriterleri. Gerektiğinde uzman denetimi.

<!-- insert:checklist -->

### Bu yöntem bütün hataları yakalar mı?

Hayır. İki yapay zekâ aynı hatayı kaçırabilir, yanlış varsayım yapabilir veya yetersiz testler yazabilir. Bu iş akışı profesyonel güvenlik denetiminin, uzman doğrulamasının ya da insan sorumluluğunun yerine geçmez. Amacı tek bir AI değerlendirmesine bağımlılığı azaltmak ve geliştirmeyi daha izlenebilir hale getirmektir.

Vibe Coding yazılım geliştirmeyi erişilebilir kılıyor. Ancak hız arttıkça doğrulama disiplininin önemi azalmıyor; artıyor. Kendi uygulamalarımda benimsediğim yaklaşım artık şu:

**Yapay zekâ geliştirir. Yapay zekâ denetler. Kanıtlar karara yön verir. İnsan onaylar.**
