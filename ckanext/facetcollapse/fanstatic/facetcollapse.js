/* Collapsible facets, for the Bootstrap 5 and Font Awesome 6 of CKAN 2.11+ */
(function ($) {

  var FILTERS = ".secondary .filters";
  // Font Awesome 6 names, plus the old Font Awesome 4 ones that themes may style
  var ICON_COLLAPSED = "fa-square-caret-right fa-caret-square-o-right";
  var ICON_EXPANDED = "fa-square-caret-down fa-caret-square-o-down";

  // Facets asked for in the URL with "Show more" (_FACET_NAME_limit=0)
  function facetsInUrl() {
    var names = [];
    new URLSearchParams(window.location.search).forEach(function (value, param) {
      var match = param.match(/^_(.+)_limit$/);
      if (match) {
        names.push(match[1]);
      }
    });
    return names;
  }

  function expand($module) {
    $module.children(".collapse").addClass("show");
  }

  function setUp() {
    $(FILTERS).each(function () {
      var $filters = $(this);
      // The page can be set up more than once (HTMX replaces its content)
      if ($filters.data("facetcollapse-ready")) {
        return;
      }
      $filters.data("facetcollapse-ready", true);

      // wrap the collapsible elements
      $filters.find("nav").each(function () {
        $(this).next(".module-footer").addBack().wrapAll("<div class='collapse' />");
      });
      $filters.find(".empty").wrap("<div class='collapse' />").closest(".module").addClass("nothing-to-reveal");

      var $modules = $filters.find(".collapse").parent();
      var inUrl = facetsInUrl();
      var $selected = $modules.filter(function () {
        var $heading = $(this).children(".module-heading");
        return inUrl.some(function (name) {
          return $heading.hasClass("h2_" + name);
        });
      });

      if ($selected.length) {
        // a facet asked for in the URL is expanded, ignoring other settings
        $selected.each(function () {
          expand($(this));
        });
      } else {
        var state = $("#facetcollapse-settings").attr("data-collapse-default");
        $filters.attr("data-collapse-default", state);
        if (state === "expand-first") {
          expand($filters.find("nav").first().closest(".module"));
        } else if (state === "expand-navs") {
          $filters.find("nav").each(function () {
            expand($(this).closest(".module"));
          });
        } else if (state === "expand-all") {
          $modules.each(function () {
            expand($(this));
          });
        }
      }

      // a facet with a filter applied is always expanded: the user sees what is filtering
      $modules.has(".nav-item.active").each(function () {
        expand($(this));
      });

      $modules.each(function () {
        var $module = $(this);
        var expanded = $module.children(".collapse").hasClass("show");
        $module.addClass(expanded ? "expanded" : "collapsed");
        $module.children(".module-heading")
          .css("cursor", "pointer")
          .append(
            '<i class="toggle-icon fa fa-regular ' + (expanded ? ICON_EXPANDED : ICON_COLLAPSED) + '" aria-hidden="true"></i>'
          );
      });
    });
  }

  // HTMX runs this file again when it replaces the page: bind only once
  if (!window.ckanextFacetcollapse) {
    window.ckanextFacetcollapse = true;

    // toggle with heading click
    $(document).on("click", FILTERS + " .module-heading", function () {
      var $heading = $(this);
      var $content = $heading.next(".collapse");
      if (!$content.length) {
        return;
      }
      $content.collapse("toggle");
      $heading.parent().toggleClass("collapsed expanded");
      $heading.children(".toggle-icon").toggleClass(ICON_COLLAPSED + " " + ICON_EXPANDED);
    });

    // CKAN 2.12 replaces the facets with HTMX after each search
    document.addEventListener("htmx:afterSettle", setUp);
    document.addEventListener("htmx:oobAfterSwap", setUp);
  }

  $(setUp);

})(window.jQuery);
