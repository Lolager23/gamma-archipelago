# Licence and redistribution review

On 7 December 2026 Owen selected MIT for the owned project code and documentation.
The public repository and release packages carry [LICENSE.txt](../LICENSE.txt)
and the [separate asset notice](../NOTICE.md). The MIT grant excludes third-party
material under its own terms, particularly the noncommercial Archipelago icon.
This decision does not mark the expanded game acceptance or v1 release gates passed.

| Component | Distribution in this project's packages |
|---|---|
| Owned Python/Lua, catalogue mappings, tests/docs | MIT, copyright 2026 Owen Welch; licence and notice included in each component package |
| Anomaly/GAMMA/Haruka source, textures, sounds, binaries and saves | Not distributed; install independently through official instructions |
| Monolith/DXML | Existing installed APIs are called; no engine binaries or copied base scripts are included |
| Archipelago 0.6.8 | External pinned dependency, MIT; use upstream distribution and retain its notices |
| Archipelago coloured icon | Credited CC BY-NC 4.0 asset, copyright Krista Corkos and Christopher Wilson. Pinned PNG converted to DDS; attribution and separate noncommercial licence travel in the mod package. See `assets/archipelago/LICENSE.txt` and `mod/ARCHIPELAGO-ICON-LICENSE.txt`. |
| Python, websocket/YAML/Lua tooling and development dependencies | External pinned dependencies; no third-party binaries are bundled here |

References: [Archipelago licence](https://github.com/ArchipelagoMW/Archipelago/blob/0.6.8/LICENSE),
[Monolith source](https://github.com/themrdemonized/xray-monolith), and the
[primary resource list](resources.md). Catalogue names, IDs and compatibility
mappings describe the installed baseline; they are not redistributed game files.
The deterministic package-content tests verify the owned-file boundary plus the
explicitly credited, byte-verified icon. The asset licence remains separate from
the MIT licence for the project's owned code.

Before publishing, review the actual final archives and dependencies' notices
and obtain explicit publication approval. Experimental prereleases must retain
the unaccepted game status; full v1 still requires engine acceptance and independent
review. This review does not claim legal clearance
for distributing third-party game assets or imply affiliation with their owners.
