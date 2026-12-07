# VaultSpec Pass for Windows

The VaultSpec Pass desktop app for Windows 10 and 11: an end-to-end encrypted password manager for passwords,
one-time codes, passkeys, SSH keys and notes. Installed with a setup **.exe** (for your Windows account, no admin
rights needed) or an **.msi** (for managed installs), on x64 and ARM64.

The app's screens, encryption and sync are the Pass web app's own code, from
[pass-FE](https://github.com/VaultSpec/pass-FE) (a submodule in `pass-fe/`), running in a native window
([Tauri 2](https://tauri.app), Microsoft Edge WebView2). Everything is encrypted on your device before it is sent. See
[docs/architecture.md](docs/architecture.md) for how it fits together.

## Install

Download `VaultSpec Pass_<version>_x64-setup.exe` (or `_arm64-setup.exe`) from the [releases](../../releases) and run
it. The app updates itself when a new version is out. If WebView2 isn't on the PC yet (it comes with Windows 11), the
installer adds it.

## Build

On Windows, with Node.js 22, Rust (stable, MSVC) and the Visual Studio C++ build tools:

```powershell
git clone --recurse-submodules https://github.com/VaultSpec/pass-windows.git
cd pass-windows
npm ci
npm run app:dev      # run it, reloading on changes
npm run app:build    # src-tauri\target\release\bundle\{nsis,msi}\
```

To use newer web app screens, move the submodule: `git -C pass-fe pull origin main`, then commit `pass-fe`.

## What's next

- Connecting the browser extension (unlock from the app, lock together)
- Unlocking with Windows Hello
- SSH agent
- Notification-area icon and start at sign-in

## Code signing

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by
[SignPath Foundation](https://signpath.org). See the [code signing policy](docs/code-signing.md).

## License

GPL-3.0. See [LICENSE](LICENSE).
