# Changelog

All notable changes to `simaptic-pack-powershell-situational-awareness` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.3]

### Fixed

- All custom-generate modules still had `from empire` imports, causing `ModuleNotFoundError` at startup. Renamed to `from simaptic`.

## [1.0.2]

### Fixed

- `processes` module returns in ~1 s instead of 5+ minutes: non-elevated sessions now use `qprocess` for owner lookup (falls back to WMI `.GetOwner()` when unavailable), elevated sessions use `Get-Process -IncludeUserName`, and WoW64 detection uses the executable path instead of enumerating every loaded DLL.

## [1.0.1]

### Fixed

- `inveigh` and `smbscanner` are now marked `opsec_safe: false`: inveigh poisons LLMNR, mDNS and NBNS, and smbscanner sprays credentials over the network.

## [1.0.0]

### Added

- Initial release: the `powershell-situational-awareness` modules, split from Empire core.
