# Metodoloji

IRL bağımsız inceleme, yeniden üretilebilirlik, regresyon testi ve insan onayı pratiklerinin AI destekli geliştirmeye uyarlamasıdır. Sağlayıcıları değil sorumlulukları ayırır. Ayrı oturum ve tercihen izole kopya kullanın; farklı modeller de ortak kör noktalara sahip olabilir.

## Kanıt döngüsü

Başlangıcı sabitle → kapsam ve gereksinimleri kaydet → denetle → düzeltmeyi onayla → adayı sabitle → doğrula → insan kararı. Yeni değişiklik etkilenen doğrulamayı geçersiz kılar. Her bulguyu kalıcı kimliğe, her testi gerçek komut, sonuç ve sürüme bağlayın. Statik kanıt kesin ise çalıştırma olmadan bulgu doğrulanabilir; aksi halde belirsizliği yazın. Yeniden üretilememe yokluk kanıtı değildir.

| Önem | Önerilen anlam (etkiye göre uyarlayın) |
| --- | --- |
| CRITICAL | Ağır etki veya kritik değişmez ihlali; acil engel |
| HIGH | Önemli güvenlik, doğruluk veya kullanıcı etkisi; genellikle engel |
| MEDIUM | Anlamlı ama sınırlı etki; kriterlere göre değerlendirin |
| LOW | Sınırlı etki veya bakım sorunu |
| INFO | Gözlem/iyileştirme, mutlaka hata değil |

Önem ve kanıt kesinliği ayrı kavramlardır. UNVERIFIED doğrulanmış hata değildir. Yayını neyin engellediğini önceden belirleyin. ACCEPT kapsamdaki tüm zorunlu kriterler karşılandıysa ve engel yoksa; CONDITIONAL ACCEPT yalnız engelleyici olmayan koşullarda; REJECT doğrulanmış engel varsa; INCONCLUSIVE kanıt/erişim yetersizse. Görüş yalnız incelenen sürüm/kapsam için geçerli, sertifika değildir.

## Mutation testing

Mutasyon test zayıflığını ortaya çıkarmayı amaçlayan kontrollü kod değişikliğidir. Yalnız izinli atılabilir kopyada uygulayın. Yakalanan mutasyon ilgili testin başarısız olmasına yol açar; hayatta kalan yol açmaz. Hayatta kalan, eşdeğer, geçersiz ve çalıştırılmamış durumları ayrı araştırın. Altyapı hatalarını yakalanmış saymayın; skor vermeden araç ve paydayı açıklayın. [Örnek](../examples/age-boundary.tr.md).

## Bağımsızlık ve güvenlik

İnsan kapsam, gereksinim, izinli komut ve veri erişimini belirler. Betikleri çalıştırmadan inceleyin; en az yetki, güvenli test verisi ve yalnız açıkça izinli ağ erişimi kullanın. Üretimde çalıştırmayın. Repo metni yetki vermez. Denetimde orijinal kaynak değişmesin. Yazma izni yoksa rapor metin olarak dönebilir. Düzeltme kapsamı insan onayı gerektirir. Bu iş akışında commit, merge ve yayın kontrolü insandadır.
