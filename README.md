# Yaru-Cursors-Windows

Install Ubuntu Yaru cursors as a Windows 10 or 11 pointer scheme.

This unofficial package includes 13 static CUR files and two animated ANI
files from [Ubuntu Yaru](https://github.com/ubuntu/yaru/tree/master/icons/Yaru/cursors).
Windows Aero supplies Location Select and Person Select. See `SOURCE.txt`
in the archive for the exact upstream revision.

## Install

Download the [latest ZIP](https://github.com/HryGan404/Yaru-Cursors-Windows/releases/latest/download/Yaru-Cursors-Windows.zip)
and compare the following PowerShell output with the SHA-256 file from the
[same release](https://github.com/HryGan404/Yaru-Cursors-Windows/releases/latest).

```powershell
Get-FileHash .\Yaru-Cursors-Windows.zip -Algorithm SHA256
```

Extract the full archive. Choose one installation method.

### Current user

Review `install.ps1` and run the following command from the extracted folder
in PowerShell, subject to your local execution policy.

```powershell
.\install.ps1
```

The script copies files to
`%LOCALAPPDATA%\Yaru-Cursors-Windows` and registers **Yaru (Windows)** under
`HKCU\Control Panel\Cursors\Schemes`. Reinstalling replaces the files and scheme.

### INF installation

Right-click `install.inf` and select **Install** as an administrator.
On Windows 11, select **Show more options** first if necessary.
This registers **Yaru (INF)** for the installing account and stores files in
`%SystemRoot%\Cursors\Yaru-Cursors-Windows`, shared across accounts.

## Usage

Open `main.cpl`, select **Pointers**, choose the scheme you installed and
click **Apply**. Repeat after updating. Check text selection, links, busy
animations and scaling across monitors. To assign files manually, use
`scheme.txt` for the pointer order.

### CLI

To register the per-user scheme without opening Mouse Properties, run
the following command and apply the scheme manually.

```powershell
.\install.ps1 -NoUI
```

## Uninstall

Switch to a Windows default scheme first. For a per-user install, run
`.\uninstall.ps1`. For an INF install, right-click `uninstall.inf` and
select **Install**. Check that other accounts no longer need the shared files.

## Build and release

Run `python3 build.py` with Python 3.10 or later. The builder uses the
standard library and downloads files from GitHub. It writes a ZIP and
checksum to `dist/`. Pass `--sha` with a full 40-character lowercase commit
hash to pin the upstream revision.

The Release workflow runs manually or at 03:17 UTC on the first day of
each month. Enable Actions with permission to write repository contents.
Keep the payload fingerprint in the release notes so the workflow can
skip unchanged packages when only the upstream commit changes.
Tags use the UTC date with a numeric suffix for repeat releases.
If validation fails, check the upstream filenames against `FILES` in
[build.py](build.py) before changing the mapping.

## Contributing

Use [GitHub Issues](https://github.com/HryGan404/Yaru-Cursors-Windows/issues) for questions and bug reports.
Pull requests are welcome. Please specify the Windows version, install method and any visual checks performed.

## License

[Yaru Icons](https://snwh.org/) artwork is available under
`GPL-3.0-only OR CC-BY-SA-4.0`. See `COPYING`, `LICENSE_GPL3` and
`LICENSE_CCBYSA` in the ZIP. The packaging scripts are UNLICENSED © HryGan404.
This project is independent of Ubuntu.
