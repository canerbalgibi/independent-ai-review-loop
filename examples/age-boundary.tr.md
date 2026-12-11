# Örnek — Yaş sınırı (sentetik)

Bu kurgu örnek rapor döngüsünü gösterir; gerçek açık veya çalıştırılmış denetim değildir.

REQ-01: 18 ve üzerini kabul et. Doğru mantık `age >= 18`, hatalı aday `age > 18`. Yalnız 17 ve 19'u sınayan test iki koşulu ayıramaz.

| Yaş | Beklenen | Hatalı aday |
| --- | --- | --- |
| 17 | Ret | Ret |
| 18 | Kabul | Ret |
| 19 | Kabul | Kabul |

**P02 / IRL-001:** Gösterilen ifadelerin statik karşılaştırmasıyla CONFIRMED; önem ürün etkisine bağlıdır (örnek olarak MEDIUM). Kanıt: 18 için `>` false, `>=` true. Gerçek repo/dosya/satır: uygulanamaz. Test: NOT_RUN. Düzeltme: `>=` ve sınır assertion'ı.

**P03 / IRL-001:** ACCEPTED; aşağıda örnek düzeltme ve test. Çalıştırma: NOT_RUN; kapanış iddia etme.

**P04 / IRL-001:** Bu belgede gerçek kaynak sürümü ve bağımsız koşu bulunmadığı için UNVERIFIED. Gerçek denetimde aday kimliğini doğrula, diff'i incele, regresyon testini bağımsız çalıştır ve yeterli kanıtla kapat.

```python
def eligible(age):
    return age >= 18

assert not eligible(17)
assert eligible(18)
assert eligible(19)
```

Kontrollü mutasyon: atılabilir kopyada `>=` yerine `>` koy. Ortadaki assertion'ın başarısız olması beklenir; bu tahmindir, koşu sonucu değildir. Gerçek kullanıcı veya hukuki yaş kuralı iddiası yoktur.
