# Next release

Add proposed PRs here

# 0.1.5
 - [#14](https://github.com/okfn/ckanext-facetcollapse/pull/14) A facet with a filter applied is always expanded,
   whatever the default state is. It was collapsed and the user could not see what was filtering the results.
 - [#14](https://github.com/okfn/ckanext-facetcollapse/pull/14) CI: test CKAN 2.11 with Python 3.11 (CKAN 2.11.8 dropped Python 3.10).

# 0.1.4
CKAN 2.12 support [#13](https://github.com/okfn/ckanext-facetcollapse/pull/13)
 - The script works with Bootstrap 5 and Font Awesome 6
 - An empty `ckanext.facetcollapse.default` falls back to `collapse`.
 - Tests run on CKAN 2.11 and 2.12, with new tests for the dataset search and
   organization pages. CKAN 2.10 and older are no longer supported.
 - Fix `MANIFEST.in` and remove the Travis file.

# 0.1.3
 - [#11](https://github.com/okfn/ckanext-facetcollapse/pull/11) Include facets collapsing on the organization page.
   Also, tests started with GitHub actions.

# 0.1.2
Fix manifest file to include webassets.yml file.

# 0.1.1
Change version number because 4 years ago we released 0.1.0

# 0.0.6
2023-06-27
Fix validator for `ckanext.facetcollapse.default` to be CKAN 2.10 compatible.

# 0.0.5
2023-05-23
Prepare for CKAN 2.10
