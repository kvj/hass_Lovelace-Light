---
id: lovelace-light-integration
type: module-design
status: draft
title: Lovelace Light integration
---

## Credential boundary

The standalone dashboard authenticates to Home Assistant's WebSocket API with the access token supplied in its URL query. Existing token-bearing links remain supported. The dashboard must not write the token or authentication messages to browser logs, including on send failure.

URL-based credentials can still be exposed through history, logs, or sharing; suppressing application logs does not make the URL safe. Replacing this authentication scheme is outside the current scope.
