# GVR Solar Power
Single-company public website, customer portal and admin CMS. No inventory, payments or supplier modules.

## Windows setup
1. Create a fresh `gvr_solar_db` in pgAdmin. Run `database/schema.sql` once in its Query Tool. If the earlier 26-table schema is already installed, do not rerun the schema; the additional service/category seed statements at the end are optional.
2. Open PowerShell in `backend`:
   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Copy-Item .env.example .env
   python -c "import secrets; print(secrets.token_hex(32))"
   ```
3. Edit `.env`: database password (URL-encode special characters), generated JWT secret and frontend origin. The local database connection must use the schema owner because the schema enables RLS without public policies. Do not expose PostgreSQL publicly. For production use a dedicated restricted backend role with explicit policies/grants.
4. Run `python create_admin.py` and enter your own credentials. Run `python run.py`.
5. In a second terminal open `frontend`, run `npm install`, then `npm run dev`. Open http://localhost:5173. Admin login: http://localhost:5173/admin/login.

## CMS workflow
Upload images or MP4 in Media, then use the returned media ID in Gallery or a service/product/project/news media mapping. Create categories before products; create pages before sections. Publish content explicitly. Public projects must also be completed. Reviews are pending until approved. Guest enquiries remain unlinked; authenticated enquiries belong to the signed-in customer. Customer account email/mobile changes require a separate verified identity-change workflow; profile name and alternate contact are editable.

The schema seeds only service/category names from the old website and roles. No fake projects, reviews or customers. The hero MP4 is an original illustrated animation, not real company footage. Replace `frontend/public/solar-motion.mp4` with approved footage if desired.

## Security and deployment
Password hashing, JWT with server-side revocation, role and ownership checks, field allowlists, SQLAlchemy parameter binding, rate limits, restricted CORS, upload checks, soft deletion and admin audit entries. Configure SMTP for password recovery. SMS OTP is not implemented. Uploaded files use local disk; use persistent storage and backups. Public uploads are accessible by ID even before association with published content; set visibility PRIVATE if needed. Do not upload confidential customer material. For production use HTTPS, same-origin reverse proxy for `/api`, persistent rate-limit storage, a production WSGI server (`waitress-serve --call app:create_app` from backend), security review and integration tests. Session tokens are stored in browser sessionStorage; a hardened deployment should consider HttpOnly cookies with CSRF protection. 

## Validation status
Python syntax compilation performed. Live PostgreSQL, SMTP, browser and end-to-end testing require local setup. This is an implementation baseline, not a certified production release. CMS forms use numeric foreign-key IDs. Dashboard aggregate metrics, advanced search, identity verification, and cloud storage integration are not included.

## Visual refresh
Navy, emerald and solar-gold theme; responsive navigation, animated solar orbit, background video controls and refreshed portal styles. Existing local animated MP4 is retained. No database migration is required for this refresh. Copy your existing backend .env privately; it is intentionally excluded from this archive. Install frontend dependencies with npm ci and run npm run dev.

Homepage uses the three user-supplied 768x432 stock preview clips. Confirm commercial usage rights and replace with licensed HD masters before public deployment. No database changes.

### Portal and media update
Public navigation and footer are isolated from customer/admin routes. In Admin CMS, upload media in Media or directly in a Gallery form, choose a title and set publish status to PUBLISHED. Public Gallery shows images and Videos shows videos. For news, create the news record, then use News media to select the news ID and uploaded media. Media selectors load the first 100 records. Existing database schema is unchanged. Private media is not previewable via the public media endpoint. Frontend build requires npm dependencies; live database and browser tests remain required.

## Release 1.1
Extract into a NEW folder, stop the old Vite server, copy backend/.env and any existing backend/uploads directory, then run npm install and npm run dev -- --force from the new frontend directory. Browser title includes v1.1; portal header also shows v1.1. No schema migration is required. Admin > Photos & videos supports optional direct gallery publishing. News media is associated via News media. Existing media remains in the local uploads directory. Live database and browser testing are required before production deployment.

## V1.2 modular architecture

Backend: routes register blueprints, controllers delegate to domain operations, services handle business rules, repositories perform shared SQLAlchemy CRUD, models reflect the existing PostgreSQL schema, config defines resource allowlists, utils handle request parsing. Frontend: routes, layouts, pages, reusable components, API client, hooks, config and styles are separated. Shared CRUD remains in Workspace. Admin dashboard counts are database queries. Existing schema is unchanged.

Validation: Python syntax and frontend relative import paths checked. npm dependencies were unavailable in the offline cache; no frontend build or live PostgreSQL/end-to-end tests were run. SMTP must be configured for recovery; media storage is local. Stock preview videos require appropriate commercial licences before deployment.

## V1.3 database layers
Each of the 26 tables has an explicit SQLAlchemy model, repository and service. Shared base classes implement CRUD; existing business services enforce authorization, ownership, validation, audit and transaction commits. SQL schema remains authoritative for constraints, triggers and indexes. Do not run db.create_all() or rerun the schema on an existing database.

GET /api/admin/<resource>/<id>, GET /api/customer/<resource>/<id>, GET /api/public/<resource>/<id> now support detail retrieval with the same access rules as list endpoints. Admin enquiry-history is read-only. Auth tables and audit records are not exposed as generic writable endpoints. Internal CRUD methods are trusted server-side primitives, not authorization boundaries.

## Version 1.7 content workflow
Sign in at /admin/login. Open Photos & videos, select a JPG/PNG/WebP/MP4 file, tick Publish directly to Photos / Videos and upload. Open the public Gallery or Videos page, or the corresponding customer Explore page. For Services, Products, Projects and News, use Add new, fill details, upload attachments inside the form and save with PUBLISHED status. Products require an existing category. Public projects must be COMPLETED. Edit or delete from the admin record list. Unpublished or deleted records are excluded from public content. No database migration required. Existing uploads must be copied when moving installations. Uploads are public media assets; do not upload confidential files. Uploaded but unattached files remain in the media library. Live integration testing is required; npm offline install was blocked by missing Vite package.

## V1.8 — Service cards and CMS editing
Existing database: do not rerun schema.sql. Stop old servers, extract into a new folder, copy the existing backend/.env and backend/uploads directory privately, install dependencies and restart both servers. Existing admin credentials remain valid if using the same database. Service cards now show descriptions, features and attachments on both public and customer explore pages. Admin service cards have Edit/Delete actions; Edit scrolls to the populated form and Delete confirms, reports errors and refreshes the list. Delete is soft deletion for services. Features accept one line per item or a JSON array. Public services respect display order. No schema migration.

Local acceptance checks: sign in as admin, edit Residential Solar description and features, save and refresh public and customer pages; add a temporary service, delete it, verify it disappears from both views; verify existing image remains visible. Python syntax compilation and JSX/JS syntax transpilation checked. npm dependencies unavailable offline; full build and live PostgreSQL/browser tests not performed. Existing media and credentials are not included in the archive.
