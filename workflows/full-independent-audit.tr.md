# Full Independent Audit — Kapsamlı denetim

Karmaşık veya daha yüksek etkili ürünler için. Yüksek riskli alanlarda AI denetimi tek başına yeterli değildir; gerektiğinde nitelikli insan ve alan uzmanı incelemesi düzenleyin.

Dört promptu ([P01](../prompts/tr/01-audit-preparation.md), [P02](../prompts/tr/02-independent-audit.md), [P03](../prompts/tr/03-remediation.md), [P04](../prompts/tr/04-verification.md)) ve tüm rapor şablonlarını kullanın. Önce modül, tehdit modeli, veri kategorisi, kritik değişmez ve kabul kriteri bazında kapsam matrisi kurun. İnsan onaylı sürümlenmiş gereksinimleri kaydedin; ürün amacı uydurmak yerine varsayımları sorgulayın.

## İnceleme planı

- Mimari ve güven sınırları: giriş noktaları, yetki, ayrıcalık değişimleri, entegrasyon, depolama, veri yaşam döngüsü ve hata durumları.
- Kritik doğruluk: değişmezler, geçersiz giriş, sayısal sınırlar, eşzamanlılık, yeniden deneme, tarih/saat ve durum geçişleri.
- Bağımlılıklar: izinliyse lockfile, sabit sürüm ve bilinen açıkları inceleyin; çevrimdışı kontrolü güncel açık taraması saymayın.
- Doğrulama: bağımsız test koşusu, negatif/sınır testleri, entegrasyon ve uygun kontrollü mutasyonlar. Kapsam boşluklarını ve atlanan kontrolleri yazın. Üretim erişimi ve gerçek veri kullanmayın.
- Uygulanabilir mühendislik, güvenlik, gizlilik, alan doğrulaması, hukuk ve operasyon kriterlerini ayırın. Her biri için sorumlu, kanıt, durum ve engel kaydedin. Mühendislik testleri alan doğrulamasının yerine geçmez.

Bulgu kimliğiyle düzeltme ve doğrulamayı tekrarlayın; yeni bulgular yeni kimlik alır. Her adayı sabitleyin, ilgili diff'lerin tamamını inceleyin ve etkilenen kontrolleri yeniden çalıştırın. İnsan kalan riskleri çözer ve [kontrol listesiyle](../templates/tr/RELEASE_CHECKLIST.md) yayın kararını verir. Zorunlu kriter doğrulanmamış veya karşılanmamışsa onay vermeyin.
