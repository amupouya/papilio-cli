<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" width="540" alt="Papilio CLI">
  </picture>
  <h1>Papilio CLI</h1>
  <p>نمایش مشترک ترمینال برای پروژه‌های Papilio</p>
  <p>بر پایهٔ <a href="https://rich.readthedocs.io/">Rich</a></p>
  <p>
    <a href="CHANGELOG.md"><img alt="نسخهٔ 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="CONTRIBUTING.md"><img alt="پایتون ۳.۱۱ تا ۳.۱۴" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="LICENSE"><img alt="مجوز MIT" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="docs/README.md">مستندات</a> ·
    <a href="CHANGELOG.md">تغییرات</a> ·
    <a href="CONTRIBUTING.md">مشارکت</a> ·
    <a href="README.md">English</a>
  </p>
</div>

Papilio CLI بنر هر پروژه، کنسول‌های جدا برای نتیجه و پیام‌ها، هندلر لاگ Rich،
جدول، JSON، نوار پیشرفت و سؤال‌های تعاملی دارد. افزونهٔ اختیاری Click ظاهر
راهنمای فرمان‌ها را عوض می‌کند و پیکربندی فرمان و لاگ در خود پروژه می‌ماند.
[راهنمای ابزارها](docs/README.md)

## اجرای پیش‌نمایش

بسته را نصب کنید و پیش‌نمایش بنر شروع را ببینید.

```bash
python -m pip install papilio-cli
papilio-cli papilio-tasks --subtitle "Starting the Taskiq worker" \
  --detail "Entry point=app.tasks:broker"
```

پیش‌نمایش در ترمینال روی stderr چاپ می‌شود و هنگام هدایت خروجی چاپ نمی‌شود.
`papilio-cli --version` فقط نسخه را در stdout می‌نویسد.

```python
from papilio_cli import show_banner

show_banner("papilio-tasks", subtitle="Starting the Taskiq worker")
```

[Papilio Tasks](https://github.com/amupouya/papilio-tasks) و
[Papilio API](https://github.com/amupouya/papilio-api) از این ابزارها در CLI خودشان
استفاده می‌کنند. پیش‌نمایش هیچ‌کدام از این دو پروژه را نصب یا اجرا نمی‌کند.

## مجوز

[MIT](LICENSE)
