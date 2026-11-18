# Kiro Crew app registry

This repository contains a portable Kiro Crew app catalog. It has no credentials,
personal paths, or private deployment configuration. The catalog lists approved
application repositories; it does not grant permission to read them.

## Install

1. Open **Apps → Discover → Manage app sources** in Kiro Crew.
2. Add this registry repository on `latest` for stable packages, or `next` for development.
3. Review the registry and grant Git-credential trust through Kiro Crew's settings.
   Use your own authorized GitHub account. Private repositories require access.
4. Install and enable **Registry Management** to manage additional sources and updates.

Keep credentials, browser sessions, installed app data, and deployment settings
private. A shared catalog never contains them.

## Release channels

Only two long-lived distribution branches are used:

- `latest`: verified stable packages.
- `next`: reviewed work awaiting stable promotion.

An entry's `branch` controls the installed app version. Selecting a registry branch
alone does not override the branch written into its entries.

`catalog.json` stores neutral app IDs and repository URLs. Render its distribution
index before publishing each channel:

```bash
python3 scripts/render_registry.py --channel next
python3 scripts/check_portability.py --registry app-registry.json --channel next
python3 -m unittest discover -s tests -v
```

Use `--channel latest` when preparing the stable branch. The distribution indexes
are allowed to differ only in their selected app channel for the same release.
Promote useful changes before retiring a feature branch; preserve historical refs
in the internal repository according to the team's release procedure.

## Private deployments

Maintain any private catalog outside this repository. It uses the same list of
`name` and `repo` objects as `catalog.json`. Render it to a separate private registry
working directory, not over the checked shared index:

```bash
python3 scripts/render_registry.py --catalog /path/to/private/catalog.json \
  --channel latest --output /path/to/private/registry/app-registry.json
```

Keep that deployment catalog and its generated registry private. Existing installed
sources must remain configured until a replacement catalog is readable and every
required app can be installed. Regenerating this index does not migrate app data,
repair app code, or change an existing installation.

## Catalog

| App ID | Repository |
| --- | --- |
| `asset-bridge` | `haal-ai/kiro-crew-asset-bridge` |
| `brain` | `haal-ai/kiro-crew-brain` |
| `canvas` | `haal-ai/kiro-crew-canvas` |
| `code-health` | `haal-ai/kiro-crew-code-health` |
| `confluence-publisher` | `haal-ai/kiro-crew-confluence-publisher` |
| `kiro-crew-hello` | `haal-ai/kiro-crew-hello` |
| `history-bench` | `haal-ai/kiro-crew-history-bench` |
| `idea-intake` | `haal-ai/kiro-crew-idea-intake` |
| `initiatives` | `haal-ai/kiro-crew-initiatives` |
| `local-review-sage` | `haal-ai/kiro-crew-local-review-sage` |
| `obaa` | `haal-ai/kiro-crew-obaa` |
| `onboarding` | `haal-ai/kiro-crew-onboarding` |
| `personal-hub` | `haal-ai/kiro-crew-personal-agi` |
| `presentation-forge` | `haal-ai/kiro-crew-presentation-forge` |
| `registry-management` | `haal-ai/kiro-crew-registry-management` |
| `reverse-sdd` | `haal-ai/kiro-crew-reverse-sdd` |
| `team-hub` | `haal-ai/kiro-crew-team-hub` |
| `traincast` | `haal-ai/kiro-crew-traincast` |
| `virtual-product-animator` | `haal-ai/kiro-crew-virtual-product-animator` |
| `virtual-support-engineer` | `haal-ai/kiro-crew-virtual-support-engineer` |
| `virtual-working-engineer` | `haal-ai/kiro-crew-virtual-working-engineer` |
| `vuln-radar` | `haal-ai/kiro-crew-vuln-radar` |
| `workspace-switcher` | `haal-ai/kiro-crew-solutions` |

Registry Management uses the app ID `registry-management`. A renamed app needs an
explicit installed-state and trust migration; a new name does not move old data.
All listed apps remain subject to their own prerequisites and release checks.

## Validation

The checker examines definitions without running setup scripts. Tests build only
temporary local fixtures. CI runs the portability suite on macOS, Linux, and Windows.
Static validation does not prove that each app works on every operating system.
