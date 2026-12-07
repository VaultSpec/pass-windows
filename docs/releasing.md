# Releasing

1. Move `pass-fe` to the pass-FE commit to ship, set the version in `package.json` (the app, the packages and the
   update feed all take it from there), and update `src-tauri/Cargo.toml`'s `version` to match.
2. Commit, tag `vX.Y.Z`, push the tag. The Build workflow makes a draft release with the packages and `latest.json`.
   With code signing on, approve its two signing requests in SignPath (the app, then the installers) while it runs.
3. Check the draft (install a package), then publish it. Publishing is what makes running apps update.

## One-time setup (repository secrets)

The updater's public key (the `.key.pub` contents) goes in `src-tauri/tauri.conf.json` under `plugins.updater.pubkey`.

| Name | Kind | What |
| --- | --- | --- |
| `TAURI_SIGNING_PRIVATE_KEY` | secret | Updater signing key, from `npx tauri signer generate -w vaultspec-pass-updater.key` (the file's contents). Keep the key file and its password offline; losing it means existing installs can't update. |
| `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` | secret | Its password |

The same updater key can be used for Linux and Windows.

## Code signing (SignPath Foundation)

Signing happens in the Build workflow once these exist:

| Name | Kind | What |
| --- | --- | --- |
| `SIGNPATH_API_TOKEN` | secret | API token of a SignPath user with submitter rights on the project |
| `SIGNPATH_ORGANIZATION_ID` | variable | The SignPath organization ID |
| `SIGNPATH_PROJECT_SLUG` | variable | The SignPath project's slug |
| `SIGNPATH_SIGNING_POLICY_SLUG` | variable | `release-signing` (or `test-signing` before the release certificate is issued) |

In SignPath, the project needs the GitHub.com trusted build system linked, and two artifact configurations with the
slugs `app` and `installers`, from `.signpath/app.xml` and `.signpath/installers.xml`.

To test the whole pipeline without SignPath, run the Build workflow by hand with "self-signed test": it signs with a
throwaway certificate and checks every signature survives packaging. A tag build never uses it.
