# Multi-tenant photography demo website

A static, mobile-first website for Indian photography studios. It uses only HTML5, CSS3 and vanilla JavaScript. It runs on GitHub Pages with no build step, no server and no database.

Each of your customers gets their own demo link. The page reads their business details from one central config file.

---

## 1. Publish on GitHub Pages

1. Create a repository, for example `photo-demo`, and upload **everything in this folder**, including the hidden `.nojekyll` file.
2. On GitHub, open **Settings → Pages**. Set the source to **Deploy from a branch**, then pick `main` and `/ (root)`.
3. After a minute the site is live at `https://USERNAME.github.io/photo-demo/`.
4. Replace `https://USERNAME.github.io/REPOSITORY-NAME/` with your real URL in these three places:
   - `assets/js/site-config.js` (`siteUrl`)
   - `sitemap.xml`
   - `robots.txt`

   Search and replace across the HTML files too, so the static canonical tags match. `tools/build.py` has a `SITE_URL` constant if you regenerate the pages.

## 2. Give each customer a unique demo link

All customer data lives in **`assets/js/site-config.js`**. To add a customer, copy one block inside `tenants`, give it a new ID (lowercase, with hyphens) and fill in:

| Field | Example |
|---|---|
| `businessName` | Little Lotus Studios |
| `tagline` | Where little moments become lifelong memories. |
| `photographerName` | Karthik Raman |
| `phone` / `whatsapp` | `+91 98765 43210` / `919876543210` (digits only) |
| `email`, `address` | used in the footer, contact page and schema |
| `city`, `state` | used in headings, SEO titles and schema across the site |
| `areasServed` | list of localities, shown on every service page |
| `googleMapsUrl` | link for "View on Google Maps"; the contact page map embeds the `address` |
| `facebook`, `instagram`, `youtube`, `pinterest` | leave `""` to hide an icon |
| `stats`, `reviews`, `foundedYear`, `hours` | stats counters, rating line, studio hours |
| `logo` (optional) | URL of a logo image. Without one, the business initials are used. |
| `shareImage` (optional) | social sharing image URL |

The customer's demo link is:

```
https://USERNAME.github.io/photo-demo/?c=CUSTOMER-ID
```

Examples using the three sample customers:

- `.../?c=little-lotus-chennai` (Chennai, Tamil Nadu; this is also the default)
- `.../?c=rangoli-frames-hyderabad` (Hyderabad, Telangana)
- `.../?c=kovai-clicks-coimbatore` (Coimbatore, Tamil Nadu)

How it works:
- `?c=` picks the customer. Every internal link keeps it, so all pages show that customer.
- The choice is also stored in the visitor's browser. A visitor who returns to the plain URL sees the same customer again.
- An unknown ID shows `defaultTenant`.
- Page titles, meta descriptions, Open Graph tags and the LocalBusiness, ProfessionalService, Breadcrumb, Service and FAQ schema are all filled in from the config.

> ⚠️ `site-config.js` is a public file, so anyone can read it. Only put details there that the customer is happy to show publicly.

## 3. Pages (from the top menu)

| Menu | URL |
|---|---|
| Home | `/` |
| About Us | `/about/` |
| Services (+ drop-down) | `/services/` and 9 service pages under `/services/<service>/` |
| Contact Us | `/contact/` |
| Gallery | `/gallery/` |

Plus `404.html`, `sitemap.xml`, `robots.txt` and `.nojekyll`.

The service URLs don't contain a city, because the city changes per customer.

## 4. Booking form

There is no server, so the booking form does not send email. Submitting it opens WhatsApp with the enquiry already typed in, addressed to the customer's `whatsapp` number.

## 5. Images

- All photos are HD images from **Unsplash** under the Unsplash License, which allows free commercial use with no attribution required. They are loaded from Unsplash's CDN with responsive sizes from 480 to 2000 px wide.
- `data/image-manifest.json` lists every image, its category, the pages it is used on, and its Unsplash page. Where no exact category existed, it records which closest match was used (for example, kids-model and pre-birthday).
- No photos, logos or text were copied from the reference website.
- For a real launch, replace the images with the studio's own work. Change the IDs in `tools/content.py` and rebuild, or edit the HTML directly.

## 6. Folder structure

```
index.html            Home
about/ services/ contact/ gallery/
assets/css/styles.css       base styles (mobile-first)
assets/css/responsive.css   breakpoints 320 → 1920
assets/js/site-config.js    ★ central customer config
assets/js/main.js           tenant loading, SEO/schema, forms, animations
assets/js/navigation.js     sticky header, mobile menu, drop-down
assets/js/gallery.js        gallery tabs + lightbox
assets/images/favicon.svg
data/services.json          service data (reference)
data/image-manifest.json    image sources per service
tools/                      optional page generator (not needed for hosting)
404.html  robots.txt  sitemap.xml  .nojekyll
```

## 7. Editing content (optional)

The HTML pages are generated from `tools/content.py` (text and images) and `tools/build.py` (templates). After changing either one, run:

```
python3 tools/build.py
```

Commit the regenerated HTML afterwards. GitHub Pages itself never runs a build.

## 8. Tested

The layout was checked at 320, 360, 375, 390, 393, 414, 430, 768, 820, 1024, 1280, 1366, 1440 and 1920 px:

- no horizontal scrolling or overflowing elements
- the mobile menu and Services drop-down open and close properly
- the sticky header never covers content
- iPhone safe areas are handled with `env(safe-area-inset-*)`
