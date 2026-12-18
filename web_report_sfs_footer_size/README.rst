.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=====================================================
Standard report formatting - configurable footer size
=====================================================

* Report's footer upper padding can be changed from General settings

Configuration
=============
\-

Usage
=====
* Install the module and go to General settings to set the padding value

Known issues / Roadmap
======================
\-

Changelog
=========

19.0.1.0.0 (2026-12-18)
-----------------------

* Ported to Odoo 19 from 17.0.1.0.2. The inherited
  ``web_report_sfs.footer`` template and the ``base_setup`` settings view
  anchor are unchanged in v19, so no structural changes were needed.
* Fixed: the footer padding setting never took effect. The
  ``<t t-if>`` / ``<t t-set>`` elements inside the ``position="attributes"``
  block of the report template are silently dropped by view inheritance,
  so ``footer_padding`` was always undefined and the footer rendered an
  invalid ``padding-top: Noneem``, which also overrode the static 3em
  fallback of the inherited template (footers had no upper padding). The
  padding value is now computed inline (``company.web_footer_size or 3``).
* Behavior change: with the fix above, the footer now actually gets its
  upper padding: the configured value, or the 3em default when unset.
* Removed the redundant ``store=True`` on the related field in
  ``res.config.settings`` (matches the sibling ``web_report_sfs`` pattern).

Credits
=======

Contributors
------------

* Timo Kekäläinen <timo.kekalainen@futural.fi>
* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
