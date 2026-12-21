# Space Grotesk FA

![نمونه‌ی فونت](docs/specimen.png)

<div dir="rtl">

گسترش فارسی و عربی فونت [Space Grotesk](https://github.com/floriankarsten/space-grotesk). حروف فارسی از صفر طراحی شده‌اند تا ضخامت، ارتفاع و فرم آن‌ها با لاتین هماهنگ باشد.

این پروژه یک نسخه‌ی مشتق غیررسمی است و وابستگی‌ای به سازنده‌ی اصلی Space Grotesk ندارد.

## امکانات

- پنج وزن: Light، Regular، Medium، SemiBold، Bold، به‌علاوه‌ی نسخه‌ی Variable (۳۰۰ تا ۷۰۰)
- الفبای کامل فارسی و عربی، به‌علاوه‌ی حروف کردی ڤ ڕ ڵ ۆ ێ ە
- ارقام فارسی و عربی، با حالت هم‌عرض (`tnum`)
- اعراب، نیم‌فاصله، لیگاتور «لا»، علائم ﷼ ٪ ٫ ٬ ، ؛ ؟
- کرنینگ برای حروف جدا مثل ر ز ژ و د

## نصب

فایل‌های پوشه‌ی [`fonts/ttf`](fonts/ttf) را دانلود کنید، باز کنید و Install را بزنید.

## محدودیت‌ها

- برای تیتر، برندینگ و رابط کاربری مناسب‌تر است تا متن‌های بلند.
- هینتینگ دستی ندارد و در اندازه‌های خیلی کوچک روی ویندوز ممکن است کمی تار دیده شود.
- با HarfBuzz، Chromium و InDesign آزمایش شده؛ در Photoshop، Illustrator و Word هنوز آزمایش نشده است.

</div>

## English

An unofficial Persian/Arabic extension of [Space Grotesk](https://github.com/floriankarsten/space-grotesk) by Florian Karsten. The Persian and Arabic glyphs are drawn from scratch to match the Latin in weight, proportion and detail. Not affiliated with the original project.

- Five static weights (300–700) and a variable font
- Full Persian and Arabic alphabets, plus Kurdish ڤ ڕ ڵ ۆ ێ ە
- Persian and Arabic digits with tabular figures (`tnum`), vowel marks, lam-alef ligatures, kerning

Known limits: best for headlines, branding and UI; no manual hinting; tested with HarfBuzz, Chromium and InDesign, not yet with Photoshop, Illustrator or Word.

### CSS

```css
@font-face {
  font-family: "Space Grotesk FA";
  src: url("fonts/webfonts/SpaceGroteskFA%5Bwght%5D.woff2") format("woff2");
  font-weight: 300 700;
  font-display: swap;
}

body { font-family: "Space Grotesk FA", sans-serif; }
.price { font-variant-numeric: tabular-nums; }
```

### Build

```bash
pip install -r source/requirements.txt
```

```bash
python source/build.py
```

`source/glyphs.py` holds the letter skeletons, `source/engine.py` turns them into outlines, and `source/build.py` replaces the `fonts/` folder with a fresh build.

## License

[SIL Open Font License 1.1](OFL.txt). Free for personal and commercial use; the font files may not be sold by themselves.
