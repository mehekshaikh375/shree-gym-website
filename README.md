# Shree Gym website

## Edit
All business details, plans, prices, services, announcements and gallery entries are in `content.json`.
New photo: put it in `images/`, add a `gallery` entry with `src`, `alt`, `caption` (compress it first, under 300 KB).
Keep "Contact Us" pricing by leaving `price` empty.

## Run
    python3 build.py && python3 -m http.server -d dist
The form only submits on Netlify.

## Deploy (Netlify)
1. Push this folder to a private GitHub repository and import it in Netlify. Edits to content.json then redeploy.
2. Forms: enable form detection, redeploy, add an email notification. Enquiries are listed under Forms (dashboard login is the admin login; turn on two-factor).
3. Add your domain (HTTPS is automatic), set `site_url` in content.json, redeploy.

## Search Console and Analytics
1. search.google.com/search-console: add the domain, verify by DNS record.
2. Submit /sitemap.xml, then use URL Inspection > Request indexing.
3. GA4: create a web stream and put the ID in `ga4_id`.
4. Test with Rich Results Test, validator.schema.org and PageSpeed Insights.

## Google Business Profile
- Claim/verify the existing listing (do not create a duplicate).
- Add the website URL. Match name, address and phone exactly.
- Correct the opening hours, set category Gym, add the real photos, ask members for honest reviews.

## Confirm with the owner
Phone, WhatsApp, email, hours, prices, coaching, restroom, NFC payments,
map pin (then set geo_verified true), consent of people in photos.
