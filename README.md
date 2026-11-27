# mangowm-spec

RPM packaging for [mango](https://github.com/mangowm/mango), a dwl-based Wayland
compositor with SceneFX effects, built in Fedora COPR.

- Source: official upstream release tags only, built against Fedora's own
  `wlroots` and `scenefx` (this repo replaces no system packages).
- A scheduled GitHub Action checks upstream every 6 hours, bumps the spec,
  test-builds it, then commits and tags `v<version>-1`.
- Every push to `main` triggers a COPR rebuild via webhook.

## Install

```
sudo dnf copr enable sauerkrautsaft/mangowm
sudo dnf install mangowm
```

## License

The spec file and scripts are licensed under MIT (see `LICENSE`).
mango itself is GPL-3.0-or-later.
