# Lovelace Light dashboards

Lovelace Light is a Home Assistant custom integration that presents an existing Lovelace dashboard in a lightweight, touch-oriented view. It reads supported cards from a sections view and updates entity states over Home Assistant's WebSocket API.

## Installation

1. In HACS, add `https://github.com/kvj/hass_Lovelace-Light` as a custom repository of type **Integration**.
2. Install **Lovelace Light dashboards** and restart Home Assistant.
3. In **Settings → Devices & services**, add the **Lovelace Light** integration.

The integration depends on Home Assistant's Lovelace integration and installs Pillow as a Python requirement. No specific Home Assistant version compatibility range is currently documented.

## Configuration

When adding the integration, provide a name and a URL slug (default: `default`). Optional fields let you provide extra CSS and YAML variables. The slug, CSS, and variables can also be changed in the integration's options.

Variables must be a YAML mapping. Supported keys are intervals in seconds:

```yaml
reconnect_after: 10
ping_interval: 15
```

These are the defaults. Extra CSS is loaded after the bundled stylesheet. For example:

```css
body {
  --bg-color: #101820;
  --gap: 6pt;
}
```

## Open a dashboard

Create or select a Lovelace dashboard with a **Sections** view containing grid sections. Then open:

```text
https://HOME_ASSISTANT/lovelace_light/SLUG/DASHBOARD/VIEW.html?token=ACCESS_TOKEN
```

Replace `SLUG` with the configured slug, `DASHBOARD` with the Lovelace dashboard's URL path, `VIEW` with the view's path (or its zero-based index when no path is configured), and `ACCESS_TOKEN` with a Home Assistant access token. For example, a dashboard at `/my-dashboard/overview` with the default slug uses `/lovelace_light/default/my-dashboard/overview.html?token=ACCESS_TOKEN`.

Optional query parameters `cols` and `rows` override the rendered grid dimensions, and `class` adds a CSS class to the dashboard root.

### Token security

**The token is part of the URL.** Treat the entire link as a password: browser history, bookmarks, proxies, server logs, screenshots, and shared links may expose it. Use HTTPS, avoid sharing the URL or using an untrusted device, and revoke a token if it may have been exposed. The frontend does not intentionally log the token, but this does not eliminate URL exposure. The integration's action handler does not enforce the WebSocket user's entity permissions when calling services, so do not rely on a restricted user's token to constrain dashboard actions.

## Supported behavior and limitations

- Only **Sections** views and their grid sections are translated. Supported card types are `tile`, `button`, `entity`, and `picture-entity`; unsupported sections and cards are skipped. Not every Lovelace card option is reproduced.
- Entity state updates and dashboard configuration changes are received over WebSocket. MDI icons are rendered as PNGs by the integration.
- Interaction is handled through touch events; mouse clicks are not currently handled. Lovelace-configured tap, hold, and double-tap actions are not reproduced. A touch sends a `tap` event and invokes a service based on the entity domain (for example, toggle for most entities, press for buttons, and trigger for automations).
- The integration creates an event entity for `tap` events, with the entity ID, dashboard, view, and card index as event attributes.
- The HTML shell, extra CSS, and icon endpoints do not require authentication; dashboard data and actions use Home Assistant WebSocket authentication.
