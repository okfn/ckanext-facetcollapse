.. image:: https://github.com/okfn/ckanext-facetcollapse/workflows/Tests%20Facet%20Collapse%20Extension%20on%20CKAN%202.11/badge.svg
   :target: https://github.com/okfn/ckanext-facetcollapse/actions/workflows/test-ckan-2.11.yml
   :alt: CKAN 2.11

.. image:: https://github.com/okfn/ckanext-facetcollapse/workflows/Tests%20Facet%20Collapse%20Extension%20on%20CKAN%202.12/badge.svg
   :target: https://github.com/okfn/ckanext-facetcollapse/actions/workflows/test-ckan-2.12.yml
   :alt: CKAN 2.12

=====================
ckanext-facetcollapse
=====================

| This extension makes the search facets collapsible.
| This includes facets for the dataset and organization pages.

.. image:: https://i.imgur.com/lTn4bZB.png


There are four available default states, which can be set via the ``ckanext.facetcollapse.default`` configuration option:

- Collapse all: ``collapse`` (This is the default value)
- Collapse all but first: ``expand-first``
- Collapse empty: ``expand-navs``
- Collapse none: ``expand-all``

A facet with a filter applied, or asked for with "Show more", is always expanded.

This settings can also be modified via the `Administrator Interface <http://docs.ckan.org/en/latest/sysadmin-guide.html#customizing-look-and-feel>`_.
A value saved there is stored in the database and wins over the one in the configuration file:

.. image:: https://i.imgur.com/CB4BkTy.png

Some classes are added to each module, in case further styling is desirable:

- ``expanded``
- ``collapsed``
- ``nothing-to-reveal`` (when no facets match the search)

If your theme replaces the facets block of the dataset search page (``secondary_content``
in ``package/search.html``) or of the organization page (``organization_facets`` in
``organization/read.html``), call ``{{ super() }}`` in it or include the snippet yourself::

    {% snippet 'facetcollapse/snippets/facetcollapse.html' %}


------------
Requirements
------------

This extension runs on CKAN 2.11 and 2.12.


------------
Installation
------------

To install ckanext-facetcollapse for development, activate your CKAN virtualenv and
do::

    git clone https://github.com/okfn/ckanext-facetcollapse.git
    cd ckanext-facetcollapse
    pip install -e .

Add the plugin to CKAN settings with

    ckan.plugins = facetcollapse
