# Quick Audit — Hızlı denetim

Küçük, düşük etkili, hassas veya yüksek riskli davranışı bulunmayan projeler için. Kimlik doğrulama, ödeme, hassas veri, ayrıcalıklı işlem, güvenlik açısından kritik mantık veya önemli başka risk ortaya çıkarsa Full Audit'e geçin.

1. İnsan: beklenen davranışı, zorunlu kriterleri, izinli komutları ve tam kaynak sürümünü belirleyin. Geliştirici: [P01](../prompts/tr/01-audit-preparation.md) ile handoff belgesini hazırlayın.
2. Denetçi: ayrı oturumda [P02](../prompts/tr/02-independent-audit.md) ile kod ve gereksinimleri inceleyin. Kritik kullanıcı akışları, giriş doğrulama, yetki, depolama, hatalar, bağımlılıklar ve mevcut testlere öncelik verin. Atlanan alanları yazın; sentetik test verisi kullanın.
3. Geliştirici: bulguları değerlendirin, kapsam onayı alın; [P03](../prompts/tr/03-remediation.md) ile asgari düzeltme ve hedefli testleri yapın.
4. Denetçi: sabit aday üzerinde [P04](../prompts/tr/04-verification.md) uygulayın. Kanıtlanmamış düzeltmeleri yeniden açın, regresyonları araştırın, gerekiyorsa tekrarlayın.
5. İnsan: [yayın kontrol listesini](../templates/tr/RELEASE_CHECKLIST.md) doldurun. Proje küçük diye doğrulamayı atlamayın.

Hızlı, kapsamın dar olmasıdır; kanıt veya güvenlik sınırlarının gevşetilmesi değildir. Sabit bir süre vaadi yoktur; gerçek karmaşıklığı değerlendirin.
