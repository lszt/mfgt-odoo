# mfgt odoo configuration

master branch is the production branch, currently running 16.0

the 16.0 branch is the staging branch for v16 developments

the 19.0 branch is the staging branch for the migration to v19

## Migration 16.0 -> 19.0

Why 19.0: 16.0 is out of Odoo's support window (only the last three
majors, 18/19/20, are supported). 20.0 is very new and most OCA modules
are not ported yet; 19.0 has a mature OCA ecosystem and stays supported
until 22.0 is released.

This is Odoo Enterprise, so the database is upgraded with Odoo's
upgrade service (upgrade.odoo.com), which goes 16 -> 19 in one request.
Request a test upgrade first and check it with this branch's modules
before upgrading production.

The upgrade service only migrates Odoo's own modules. The custom modules
in lszt/ and the OCA modules are not migrated by it: their data has to
survive through the modules' own migration scripts, or the modules have
to be uninstalled (or replaced by a dummy) before the upgrade.

Code changes done on this branch:

* OCA submodules (partner-contact, account-financial-tools) track 19.0
* all custom and dummy module versions bumped to 19.0.x
* mfgt_plane_management ported to the v17+ view syntax:
  `attrs`/`states` replaced by `invisible`/`readonly` expressions,
  `<tree>` renamed to `<list>`, onchange domain moved into the view,
  report CSS moved to `web.report_assets_common`, and the technical
  contact's mobile number dropped (`res.partner.mobile` no longer exists
  in 19.0; check how the upgrade carries mobile numbers over)

Still to check before going live:

* which OCA modules are installed in production: 27 partner-contact and
  33 account-financial-tools modules from 16.0 have no 19.0 version yet
* the disabled leftovers in profile_mfgt and mfgt_iso11649 still use
  v12 APIs (`@api.multi`) and must be ported before they are enabled
