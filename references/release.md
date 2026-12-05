# Release checklist

## Before the build

- [ ] Bump `APP_VERSION` in `core/version.py`.
- [ ] Update `version` in `pyproject.toml`.
- [ ] Update `AppVersion` in `installer/installer.iss` (or let the scaffold script do it).
- [ ] Write the changelog: added, changed, fixed, removed.
- [ ] Run `pytest` and `ruff check .`.
- [ ] Test the app manually: open, use the main feature, close, check Task Manager.
- [ ] Check the translations in every shipped language.
- [ ] Update the README screenshots if the UI changed.

## Build

```powershell
.\build.ps1
```

Expected output:

```text
dist\MyApp.exe
dist_installer\MyApp-Setup-0.1.0.exe
```

## Hashes

```powershell
py -3.13 scripts\verify_release.py --name MyApp --version 0.1.0
```

Or manually:

```powershell
Get-FileHash dist\MyApp.exe -Algorithm SHA256
Get-FileHash dist_installer\MyApp-Setup-0.1.0.exe -Algorithm SHA256
```

Publish the hashes in the release notes. Users can verify the download:

```powershell
Get-FileHash .\MyApp-Setup-0.1.0.exe -Algorithm SHA256
```

## Clean-VM test

- [ ] Install on a clean Windows 10/11 VM.
- [ ] Choose a non-English installer language.
- [ ] Launch the app. No error 740, no missing DLL.
- [ ] Use the main feature.
- [ ] Close the app. No process left in Task Manager.
- [ ] Uninstall. No folder or shortcut left.
- [ ] Reinstall. It works the second time.

## GitHub release

```powershell
gh release create v0.1.0 `
  dist_installer\MyApp-Setup-0.1.0.exe `
  dist\MyApp.exe `
  --title "v0.1.0" `
  --notes-file release-notes.md
```

The release notes should include:

- what the app does;
- what changed in this version;
- installer and portable download;
- SHA-256 for both files;
- SmartScreen warning;
- requirements (Windows 10/11 64-bit, admin if needed);
- license.

## README

- [ ] Download links point to `/releases/latest`.
- [ ] Screenshot is current.
- [ ] SmartScreen warning is visible.
- [ ] Hashes are in the release, not hardcoded in the README (they change every version).
- [ ] License is linked.

## winget (optional)

A winget manifest lets users install with `winget install MyApp`. It requires:

- a public installer URL;
- the SHA-256;
- a manifest in `microsoft/winget-pkgs`.

Use `wingetcreate`:

```powershell
wingetcreate new https://github.com/you/myapp/releases/download/v0.1.0/MyApp-Setup-0.1.0.exe
```

Submit the PR. It takes a few days to be reviewed.

## After the release

- [ ] Post the release on the channels you use.
- [ ] Watch the issue tracker for install failures.
- [ ] Check the download count after 48 hours.
- [ ] Write down what worked and what did not.

## Versioning

Use semantic versioning:

- `0.1.0`: first public build.
- `0.2.0`: new features.
- `0.2.1`: bug fixes.
- `1.0.0`: stable API and installer.

Do not reuse a version number. If the build is broken, bump the patch and publish again.
