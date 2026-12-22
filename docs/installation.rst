Installation
============

From PyPI
---------

.. code-block:: bash

    pip install sphinx-simplepdf

By default, PDFs are rendered with WeasyPrint. To use the ``prince`` PDF engine, install the optional
``prince`` extra:

.. code-block:: bash

    pip install "sphinx-simplepdf[prince]"

See :ref:`simplepdf_pdf_engine` for how to select the backend.

From source
-----------

.. code-block:: bash

   git clone git@github.com:useblocks/sphinx-simplepdf.git
   cd sphinx-simplepdf
   pip install .

Requirements
------------
**Sphinx-SimplePDF** requires **Sphinx version >= 4.4.4** to properly render the Table of Content with page counts.

macOS installation
~~~~~~~~~~~~~~~~~~
If you are using **macOS** as operating system, the chance is high that the package **pango** gets not automatically
installed when installing **Sphinx-SimplePDF**.

In this case please run also ``brew install pango``.

Windows installation
~~~~~~~~~~~~~~~~~~~~
**Sphinx-SimplePDF** is based on WeasyPrint, which is not so easy to get installed on Windows.

Please follow their instructions about
`how to install WeasyPrint on Windows <https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows>`_.

Prince
------
The optional ``prince`` extra installs `prince-pdf <https://pypi.org/project/prince-pdf/>`__, which bundles
the `Prince <https://www.princexml.com/>`__ PDF engine. Installing this extra installs Prince and is subject to
the `Prince End User License Agreement <https://www.princexml.com/license/>`__.

The ``prince-pdf`` Python wrapper is MIT-licensed, but the bundled Prince engine is proprietary. Without a
purchased license, Prince may be used only as permitted by the EULA, and generated PDFs include Prince
notices/watermarking that must not be removed. Commercial use requires an appropriate
`Prince license <https://www.princexml.com/purchase/>`__.

To use a purchased license, set ``PRINCE_LICENSE_FILE`` to the path of your license file. Set ``PRINCE_PATH`` to use
a separately installed Prince executable instead of the bundled engine.



Using Sphinx-SimplePDF directives
---------------------------------
Sphinx-SimplePDF can be called directly after the installation.

However, if you want to use the included directives, like :ref:`if-builder`, you need to add Sphinx-SimplePDF
to the list of extensions in your ``conf.py`` file::

    extensions = [
        'sphinx_simplepdf',
        # additional extensions
    ]



ReadTheDocs configuration
-------------------------
**Sphinx-SimplePDF** can be also used on `Read The Docs (RTD) <https://readthedocs.io>`_ to generate your PDF.
As it is not supported by RTD by default, you need to create a ``.readthedocs.yaml`` configuration file on the root level
of your project.

You can take the one from **Sphinx-SimplePDF** as a good example:

.. literalinclude:: /../.readthedocs.yaml
