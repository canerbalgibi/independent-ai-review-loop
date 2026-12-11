# Publications

[English](#english) · [Türkçe](#türkçe)

## English

| File | Role |
| --- | --- |
| `IRL-EN.md`, `IRL-TR.md` | Article sources (canonical) |
| `IRL-EN.pdf`, `IRL-TR.pdf` | Generated output; do not edit by hand |
| `pdf-sources.sha256` | SHA-256 of every input and of each generated PDF |

### How the PDFs are built

The Markdown files are the single source of truth. Each PDF combines the article, the four prompts from `prompts/<lang>/` (inserted verbatim), the release checklist from `templates/<lang>/RELEASE_CHECKLIST.md` and the loop diagram from `assets/`.

```bash
python3 tools/build_pdfs.py
```

```bash
python3 tools/build_pdfs.py --check
```

The first command rebuilds both PDFs and the manifest. The second verifies that every source and PDF still matches the manifest; run it before a release. Requirements: Python 3 (standard library only) and Google Chrome or Chromium for headless printing (`CHROME=/path/to/chrome` if not found). Fonts (Inter and JetBrains Mono, SIL Open Font License 1.1) are bundled in `tools/pdf/fonts/` with their license texts.

The PDF content is reproducible from the sources. The files are not byte-identical across builds, because Chrome writes creation dates and its version into the PDF.

### AI assistance and provenance

The content was prepared with AI assistance and is subject to human review and the maintainer's approval before publication.

The Turkish PDF in the original 1.0 launch package (SHA-256 `5b4fa632126bedc5cb0df9e4b7372d369322ebce3ea2175f7dbef468a0aee282`) contained an embedded C2PA "Content Credentials" manifest. Its readable fields name ChatGPT (`gpt-6-2-thinking`) as the generator, an OpenAI signing certificate and the IPTC source type `trainedAlgorithmicMedia`. The signature has not been cryptographically verified, so this record is reported as found and is not presented as evidence. That PDF was replaced because its prompts and terminology differed from the canonical Markdown files. The current PDFs are generated locally by the script above and carry no C2PA manifest.

## Türkçe

| Dosya | Rolü |
| --- | --- |
| `IRL-EN.md`, `IRL-TR.md` | Makale kaynakları (bağlayıcı sürüm) |
| `IRL-EN.pdf`, `IRL-TR.pdf` | Üretilen çıktı; elle düzenlemeyin |
| `pdf-sources.sha256` | Tüm girdilerin ve üretilen PDF'lerin SHA-256 özetleri |

### PDF'ler nasıl üretilir

Tek doğruluk kaynağı Markdown dosyalarıdır. Her PDF; makaleyi, `prompts/<dil>/` altındaki dört promptu (olduğu gibi), `templates/<dil>/RELEASE_CHECKLIST.md` kontrol listesini ve `assets/` altındaki döngü diyagramını birleştirir.

Yukarıdaki iki komut aynen geçerlidir: ilki iki PDF'i ve manifest dosyasını yeniden üretir, `--check` ise kaynakların ve PDF'lerin manifest ile hâlâ eşleştiğini doğrular. Yayından önce `--check` çalıştırın. Gereksinimler: Python 3 (yalnız standart kütüphane) ve headless yazdırma için Google Chrome veya Chromium. Fontlar (Inter ve JetBrains Mono, SIL Open Font License 1.1) lisans metinleriyle birlikte `tools/pdf/fonts/` altındadır.

PDF içeriği kaynaklardan yeniden üretilebilir. Chrome oluşturma tarihini ve sürüm bilgisini dosyaya yazdığı için dosyalar her üretimde bayt düzeyinde aynı olmaz.

### Yapay zekâ desteği ve köken bilgisi

İçerik yapay zekâ desteğiyle hazırlandı. Yayından önce insan incelemesine ve proje sahibinin onayına tabidir.

İlk 1.0 yayın paketindeki Türkçe PDF (SHA-256 `5b4fa632126bedc5cb0df9e4b7372d369322ebce3ea2175f7dbef468a0aee282`) gömülü bir C2PA "Content Credentials" kaydı içeriyordu. Okunabilir alanlarda üretici olarak ChatGPT (`gpt-6-2-thinking`), OpenAI imza sertifikası ve IPTC kaynak türü `trainedAlgorithmicMedia` yazıyor. İmza kriptografik olarak doğrulanmadı; bu nedenle kayıt bulunduğu hâliyle bildirilir, kanıt olarak sunulmaz. O PDF, promptları ve terminolojisi Markdown kaynaklardan farklı olduğu için değiştirildi. Güncel PDF'ler yukarıdaki betikle yerelde üretilir ve C2PA kaydı taşımaz.
