# Hikmetin Dönüşü – ses standardı

27 Aralık 2026'da Mecit üç denemeyi (-16, -18, -20 LUFS) dinleyip **-20 LUFS**'u seçti. Kanalın bütün videoları buna göre yapılır:

- Kâri / konuşma sesi: **-20 LUFS** (± 1)
- En yüksek anlık ses: **-3 dB**'yi geçmez
- Efektler ve müzik: okuyuşun en az 6 dB altında, okuyuşun üstüne çıkmaz
- Her video gönderilmeden önce ölçülür (`sablon-afak/kod/ses_standart.py kontrol`), rakam Mecit'e yazılır; standart dışındaki video gönderilmez.
