# Test plan (synthetic lab)
Scope: synthetic items API + static page/network/console fixtures.
Areas: happy-path CRUD reads, error codes (400/404/405/422), headers,
response schema, latency budget, network errors/slow/large assets,
console errors/repeated warnings, alt text, input labels, heading order,
title, placeholder links. Out of scope: real browser rendering, real
DevTools protocol, deployed environments, load testing.
Entry: fixtures present. Exit: all unittest cases pass; known fixture
defects in BAD_HTML/NETWORK/CONSOLE are reported, not hidden.
