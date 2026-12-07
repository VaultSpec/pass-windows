# Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by
[SignPath Foundation](https://signpath.org).

## What is signed

The Windows releases of VaultSpec Pass published on this repository's
[releases page](https://github.com/VaultSpec/pass-windows/releases): the app (`vaultspec-pass.exe`), the setup `.exe`
installers and the `.msi` installer. They are built from this repository's source by its GitHub Actions workflow
([.github/workflows/build.yml](../.github/workflows/build.yml)) and signed only from that workflow, for tagged
releases. The SignPath artifact configurations are in [.signpath/](../.signpath).

When a PC doesn't have Microsoft Edge WebView2 yet, the setup downloads Microsoft's own WebView2 installer, signed by
Microsoft.

## Team roles

- **Committers and reviewers:** members of the [VaultSpec GitHub organization](https://github.com/VaultSpec) with write
  access to this repository. Changes from anyone else come through pull requests that a member reviews.
- **Approvers:** VaultSpec organization owners. Every signing request is approved by hand in SignPath before it is
  signed.

All of them use multi-factor authentication for GitHub and SignPath.

## Privacy policy

VaultSpec Pass connects to VaultSpec's servers to sign you in and to sync your vault. Your vault is encrypted on your
device before it is sent, and VaultSpec can't read it. When you choose to, it also opens web pages in your browser and
checks this repository's releases for updates. It sends nothing else. See the
[VaultSpec Pass privacy policy](https://vaultspec.me/privacy/).
