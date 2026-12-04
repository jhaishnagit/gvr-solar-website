# GvR Solar Power — v1.9
Based on the supplied v1.8 project and visiting card. Logo and wordmark are cropped from the supplied photograph, with paper background removed approximately. Original vector artwork would improve sharpness.

Admin standalone modules disabled in navigation and admin API: pages, sections, settings, enquiries, service-media, product-media, news-media, audit, addresses, enquiry-history. Project-media is retained because it was not explicitly listed; project attachments remain supported. Media library, gallery publishing and embedded attachments remain available. Customer addresses/enquiries, public contact submissions, internal audit logging and existing public page content are retained. Admin enquiry management is no longer available.

Keep your existing database and backend/uploads. Do not rerun database/schema.sql on an existing database. Copy your local backend/.env into the updated project (rotate exposed credentials first). The archive intentionally excludes .env, virtual environment and node_modules. Install dependencies using backend requirements.txt and frontend npm ci. Start backend with python run.py and frontend with npm run dev.

Validation: Python compile check passed. Frontend build could not run because npm dependencies were not cached. Live PostgreSQL and browser tests not performed.
