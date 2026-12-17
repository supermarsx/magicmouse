# Apple Magic Mouse drivers for Windows

An unofficial mirror of Apple Boot Camp mouse drivers for **64-bit Windows on Intel or AMD**. These packages can restore scrolling when Windows pairs the mouse but only basic pointing and clicking work. Compatibility outside Apple's supported Boot Camp configurations is not guaranteed.

[![Download Magic Mouse 1 EXE](https://img.shields.io/badge/download-MM1%20EXE-2563eb?style=for-the-badge)](https://raw.githubusercontent.com/supermarsx/magicmouse/e67726cf1245d5554a26c532f3e95bc81dd403d8/magicmouse1_AppleWirelessMouse64.exe)
[![Download Magic Mouse 2 EXE](https://img.shields.io/badge/download-MM2%20EXE-2563eb?style=for-the-badge)](https://raw.githubusercontent.com/supermarsx/magicmouse/e67726cf1245d5554a26c532f3e95bc81dd403d8/magicmouse2_AppleWirelessMouse64.exe)

[![Browse versioned downloads](https://img.shields.io/badge/Versioned%20downloads-GitHub%20Releases-2563eb?style=for-the-badge)](https://github.com/supermarsx/magicmouse/releases)

[![GitHub release downloads](https://img.shields.io/github/downloads/supermarsx/magicmouse/total?label=Release%20downloads&style=flat-square)](https://github.com/supermarsx/magicmouse/releases)

No versioned bundle has shipped yet. The mirror downloads below work now but are not counted as GitHub release downloads.

| Which mouse do I have? | What to download |
| --- | --- |
| Magic Mouse 1 has a removable AA battery cover. | [MM1 installer](https://raw.githubusercontent.com/supermarsx/magicmouse/e67726cf1245d5554a26c532f3e95bc81dd403d8/magicmouse1_AppleWirelessMouse64.exe) |
| The rechargeable model has a built-in battery and a charging port on the underside. | [MM2 installer](https://raw.githubusercontent.com/supermarsx/magicmouse/e67726cf1245d5554a26c532f3e95bc81dd403d8/magicmouse2_AppleWirelessMouse64.exe). Newer hardware revisions aren't verified. |
| I want both installers and the documentation. | [Repository ZIP](https://codeload.github.com/supermarsx/magicmouse/zip/refs/heads/main) |

## Quick start

1. Download the installer for your mouse. If you got the ZIP, extract it first.
2. Check the SHA-256 below and verify the Apple digital signature in the EXE's **Properties → Digital Signatures** tab. Don't run it if either check fails.
3. Run **only** the installer for your model. Pair the mouse in Windows Bluetooth settings if it isn't already paired, then test scrolling. Restart Windows if prompted or if scrolling still doesn't work.

For an Intel Mac running Windows with Boot Camp, prefer [Apple's supported download and installation instructions](https://support.apple.com/en-us/102465). This repository isn't affiliated with Apple and doesn't provide native Windows on ARM drivers.

## Verify the download

In PowerShell, from the download directory:

```powershell
Get-FileHash .\magicmouse1_AppleWirelessMouse64.exe -Algorithm SHA256
```

Replace the filename with the MM2 installer if that's the file you downloaded.

| Installer | SHA-256 |
| --- | --- |
| MM1 | `dfb4980f1ecbbd1ac9c90db435572480f040d185a84d7e96cb116b03e7f0c584` |
| MM2 | `70a56dee6efac4032521a383ee85686fa71f2c2fdd637f05c87d74c48b6b6ebb` |

The checksum verifies that the file matches this mirror. It doesn't establish who signed it; check the signature separately.

## Releases and support

[GitHub Releases](https://github.com/supermarsx/magicmouse/releases) is where versioned bundles appear if published. The repository ZIP above is a separate download from the main branch.

For reproducible packaging, maintainers can manually run **Package drivers** from Actions on `main`. The default mode checks and packages the repository files without uploading them. Publishing requires confirmed redistribution rights for these exact Apple files and valid Windows signature checks.

[Open an issue](https://github.com/supermarsx/magicmouse/issues) for a reproducible problem or an incorrect download. Include the mouse model, Windows version, and what happened. This volunteer mirror provides no warranty or guarantee of compatibility.
