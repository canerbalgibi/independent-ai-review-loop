# Independent AI Review Loop (IRL)

[English](README.md) · [Türkçe](README.tr.md)

**Yapay zekâ geliştirir. Yapay zekâ denetler. Kanıtlar karara yön verir. İnsan onaylar.**

AI destekli yazılım geliştirme için modelden bağımsız, uygulanabilir bir kod denetim iş akışı. Geliştirici ile denetçinin rollerini ayırır, yeniden üretilebilir kanıt ister, düzeltmeleri bağımsız doğrular ve yayın kararını insanda tutar.

![Denetim döngüsü: hazırlık, denetim, düzeltme, doğrulama, insan kararı; açık bulgular düzeltmeye döner](assets/review-loop-tr.svg)

## Başlangıç

Kurulum, API anahtarı veya belirli bir AI sağlayıcısı gerekmez. Kaynak koda yetkili erişimi olan iki ayrı oturum kullanın. Farklı model tercih edilebilir ama bağımsızlık garanti edilmez.

1. Düşük riskli proje için [Quick Audit](workflows/quick-audit.tr.md), daha kapsamlı veya riskli proje için [Full Independent Audit](workflows/full-independent-audit.tr.md) seçin.
2. Beklenen davranışı, kapsamı, izinleri, zorunlu yayın kriterlerini ve test ortamını belirleyin. İncelenecek sürümü sabitleyin; sırları veya üretim verilerini paylaşmayın.
3. Aşağıdaki promptları ilgili oturumlara gönderin. Handoff içeriğini doğrulanmış sonuç saymayın. Denetimde orijinal kod değişmesin.
4. Bulguları değerlendirin ve düzeltme kapsamını onaylayın. Düzeltilen sürümü sabitleyip bağımsız doğrulatın. Engelleyici bulgu veya zorunlu kontrol açıkken döngüye devam edin.
5. İnsan kararını [yayın kontrol listesine](templates/tr/RELEASE_CHECKLIST.md) kaydedin. Denetim görüşü yayın yetkisi değildir.

| Aşama | Rol | Prompt | Rapor şablonu |
| --- | --- | --- | --- |
| 01 Hazırlık | Geliştirici | [P01](prompts/tr/01-audit-preparation.md) | [Handoff](templates/tr/AUDIT_HANDOFF.md) |
| 02 Denetim | Denetçi | [P02](prompts/tr/02-independent-audit.md) | [Denetim](templates/tr/INDEPENDENT_AUDIT_REPORT.md) |
| 03 Düzeltme | Geliştirici | [P03](prompts/tr/03-remediation.md) | [Düzeltme](templates/tr/REMEDIATION_REPORT.md) |
| 04 Doğrulama | Denetçi | [P04](prompts/tr/04-verification.md) | [Doğrulama](templates/tr/INDEPENDENT_VERIFICATION_REPORT.md) |

## Kanıt ne demek?

Kaynak sürümü, dosya ve satır, beklenen ve gözlenen davranış, yeniden üretim adımları, test komutu ve gerçek sonuç, kısıtlar. Geçen test sayısı, AI güven beyanı veya geliştiricinin sözü tek başına yeterli değildir. [Sentetik örnek](examples/age-boundary.tr.md).

## Dokümantasyon

- [Metodoloji](docs/methodology.tr.md) · [Sınırlar](docs/limitations.tr.md)
- [Ally vaka notu](case-studies/ally.tr.md) — doğrulanmamış sayı veya özel kod içermez.
- [Türkçe makale](publications/IRL-TR.md) ([PDF](publications/IRL-TR.pdf)) · [İngilizce makale](publications/IRL-EN.md) ([PDF](publications/IRL-EN.pdf)) · [PDF'ler nasıl üretilir](publications/README.md)
- [Katkı rehberi](CONTRIBUTING.md) · [Güvenlik](SECURITY.md) · [Sürüm geçmişi](CHANGELOG.md)

IRL mevcut mühendislik pratiklerinin uyarlamasıdır; bilimsel yenilik, sertifika veya otomatik güvenlik tarayıcısı değildir. Yüksek riskli projelerde uzman insan incelemesi ve ek doğrulamalar gerekebilir.

## Yapay zekâ desteği

Bu repodaki promptlar, dokümanlar, diyagramlar ve makaleler yapay zekâ desteğiyle hazırlandı. Yayından önce insan incelemesine ve proje sahibinin onayına tabidir. Önceki taslaklarda bulunan köken (provenance) meta verisi kriptografik olarak doğrulanmadı ve kanıt olarak sunulmaz; ayrıntı için [publications/README.md](publications/README.md).

## Lisans ve durum

[MIT](LICENSE) © 2026 Caner Bal. 1.0.0 sürümü 11 Aralık 2026'da yayımlandı.
