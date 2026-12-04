def locate_dir():
    return __path__[0]

LL_HTML = """
<!doctype html>
<html>
    <head>
      <meta charset="utf-8" />
      <link rel="stylesheet" href="/lovelace_light/index.css?ts={ts}" />
      <link rel="stylesheet" href="/lovelace_light/{slug}.extra.css?ts={ts}" />
      <script>
        const lovelaceLightDashboard = {{
            "slug": "{slug}",
            "id": "{id}",
            "page": "{page}",
        }};
        const lovelaceLightConfig = {{
          {config}
        }};
      </script>
      <script type="module" src="/lovelace_light/index.js?ts={ts}"></script>
    </head>
    <body class="body">
    <div id="root" class="dashboard"></div>
    <div id="connection" class="connection_indicator"></div>
    <div id="screensaver" class="screensaver">
      <div id="glass"></div>
    </div>
    </body>
</html>
"""

LL_CSS = """
#screensaver #glass {{
    width: {screensaver_size}px;
    height: {screensaver_size}px;
    margin-top: -{screensaver_radius}px;
    margin-left: -{screensaver_radius}px;
    transition: transform {screensaver_speed}s;
}}

{extra_css}
"""
