import re

import pytest
from ckan.plugins import toolkit
from ckan.tests import factories


ASSET_RE = re.compile(r'<script[^>]+src="([^"]*facetcollapse[^"]*\.js[^"]*)"')


def _assert_collapsible_facets(app, response, default='collapse'):
    """ The page wraps the facets for our script and loads the script """
    body = response.body
    assert 'id="facetcollapse-settings" data-collapse-default="{}"'.format(default) in body
    # The facets of CKAN core, with our heading
    assert 'class="filters"' in body
    assert '<h2 class="module-heading">' in body

    asset = ASSET_RE.search(body)
    assert asset, 'The facetcollapse script is not included in the page'
    script = app.get(asset.group(1))
    assert script.status_code == 200
    assert 'facetcollapse-settings' in script.body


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
        assert '<h2 class="module-heading h2_tags">' in response.body
        # Only the facet in the URL is marked
        assert response.body.count('class="module-heading h2_') == 1

    def test_dataset_search_with_active_filter(self, app):
        """ A filter applied marks its item as active: the script expands that facet """
        factories.Dataset(tags=[{"name": "economy"}])

        response = app.get(toolkit.url_for("dataset.search", tags="economy"))

        assert response.status_code == 200
        assert response.body.count('<li class="nav-item  active">') == 1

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
