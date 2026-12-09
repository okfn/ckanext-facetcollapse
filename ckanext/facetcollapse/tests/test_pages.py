import re

import pytest
from ckan.plugins import toolkit
from ckan.tests import factories


ASSET_RE = re.compile(r'<script[^>]+src="([^"]*facetcollapse[^"]*\.js[^"]*)"')


def _assert_collapsible_facets(app, response, default='collapse'):
    """ The page wraps the facets for our script and loads the script """
    body = response.body
    assert 'class="filters" data-collapse-default="{}"'.format(default) in body
    # Our facet heading, with the filter icon
    assert '<i class="fa fa-filter"></i>' in body

    asset = ASSET_RE.search(body)
    assert asset, 'The facetcollapse script is not included in the page'
    script = app.get(asset.group(1))
    assert script.status_code == 200
    assert 'data-collapse-default' in script.body


@pytest.mark.usefixtures("with_plugins", "clean_db", "clean_index")
class TestCollapsibleFacets:

    def test_dataset_search(self, app):
        factories.Dataset(tags=[{"name": "economy"}])

        response = app.get(toolkit.url_for("dataset.search"))

        assert response.status_code == 200
        _assert_collapsible_facets(app, response)

    def test_dataset_search_with_expanded_facet(self, app):
        """ "Show more" on a facet marks its heading: the script expands it """
        factories.Dataset(tags=[{"name": "economy"}])

        response = app.get(toolkit.url_for("dataset.search", _tags_limit=0))

        assert response.status_code == 200
        assert 'class="module-heading h2_tags"' in response.body

    def test_organization_page(self, app):
        organization = factories.Organization()
        factories.Dataset(owner_org=organization["id"], tags=[{"name": "economy"}])

        response = app.get(toolkit.url_for("organization.read", id=organization["name"]))

        assert response.status_code == 200
        _assert_collapsible_facets(app, response)

    @pytest.mark.ckan_config("ckanext.facetcollapse.default", "expand-first")
    def test_default_state_comes_from_the_config(self, app):
        factories.Dataset(tags=[{"name": "economy"}])

        response = app.get(toolkit.url_for("dataset.search"))

        _assert_collapsible_facets(app, response, default="expand-first")
