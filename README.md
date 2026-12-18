# Hồ Sơ Thiên Hà — blog chuyên đề

Static site (GitHub Pages) tại https://hosothienha.com

- 10 chuyên đề · 100 kỳ · 719 sơ đồ/hình minh họa
- Build: `python3 build_site.py` (nguồn nội dung: `/tmp/site_content4.json`)
- Deploy: push lên `main` → GitHub Pages tự phục vụ từ thư mục gốc

## Cấu trúc
| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Trang chủ |
| `series/s1..s10/` | Trang chuyên đề |
| `muc-luc/` | Mục lục 100 kỳ |
| `series/sN/NN-<slug>/` | Trang từng kỳ |
| `gioi-thieu/` | Giới thiệu |
| `assets/img/ky/` | Ảnh minh họa từng kỳ (nén 1100px) |
| `assets/img/series/` | Bìa 10 chuyên đề |
| `sitemap.xml`, `robots.txt` | SEO |
| `assets/img/og/` | Ảnh chia sẻ 1200×630 (kyNNN, sNN, home) |

> Lưu ý: tệp nguồn của `build_site.py` không còn; các trang hiện được sửa trực tiếp.
