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

Port v17 -> v19
* Fixed: the footer padding setting never took effect. The
  padding value is now computed inline (``company.web_footer_size or 3``).
* Removed the redundant ``store=True`` on the related field in
  ``res.config.settings`` (matches the sibling ``web_report_sfs`` pattern).

Credits
=======

Contributors
------------

* Timo Kekäläinen <timo.kekalainen@futural.fi>
* Timo Talvitie <timo.talvitie@futural.fi>
* Joonas Lahtinen <joonas.lahtinen@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
